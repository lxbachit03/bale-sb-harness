"""Run against an isolated vault. No personal note is read or written by these tests."""
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

import brain as b

DAY = date(2026, 12, 16)


class VaultTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        for period in b.PERIODS:
            sections = "".join(f"\n## {h}\n" for p, h in b.REPORTS.values() if p == period)
            b.create(self.root / b.TEMPLATES / f"{period.title()}.md",
                     "---\ntype: " + period + '\ncreated: "{{date:YYYY-MM-DD}}"\n---\n{{title}}\n' + sections)

    def test_portable_clone_and_explicit_vault(self):
        project = self.root / "Bản sao Second Brain"
        project.mkdir()
        script = project / "harness-vault" / "09 - System" / "brain.py"
        script.parent.mkdir(parents=True)
        shutil.copyfile(b.__file__, script)
        sibling = project / "harness-vault"
        shutil.copytree(self.root / b.TEMPLATES, sibling / b.TEMPLATES)
        cmd = [sys.executable, "-X", "utf8", "-B", str(script)]
        args = ["journal", "daily", "--date", DAY.isoformat()]
        subprocess.run(cmd + args, cwd=self.root, check=True, capture_output=True)
        self.assertTrue(b.journal_path(sibling, "daily", DAY).exists())
        self.assertFalse(b.journal_path(self.root, "daily", DAY).exists())
        subprocess.run(cmd + ["--vault", str(self.root)] + args,
                       cwd=project, check=True, capture_output=True)
        self.assertTrue(b.journal_path(self.root, "daily", DAY).exists())

    def test_capture_idempotent(self):
        path = b.capture(self.root, "Chủ đề", "Lần đầu", DAY)
        self.assertEqual(path, b.capture(self.root, "Chủ đề", "Lần đầu", DAY))
        with self.assertRaises(ValueError):
            b.capture(self.root, "CHỦ ĐỀ", "Lần khác", DAY)
        self.assertIn("Lần đầu", path.read_text(encoding="utf8"))
        self.assertEqual(list(b.context(self.root, "inbox", DAY)), ["00 - Inbox/Chủ đề.md"])

    def test_unsafe_name(self):
        for name in ("", "..", "../Home", r"..\x", "D:foo", "CON", "A|B", ".obsidian", "NUL.txt"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                b.capture(self.root, name, "x", DAY)
        with self.assertRaises(ValueError):
            b.local(self.root, "../outside.md")

    def test_date_and_week(self):
        day = date(2027, 1, 1)
        path = b.journal(self.root, "weekly", day)
        self.assertEqual(path.name, "2026-W53.md")
        self.assertNotIn("{{", path.read_text(encoding="utf8"))
        self.assertEqual(path, b.journal(self.root, "weekly", date(2026, 12, 31)))
        b.journal(self.root, "daily", date(2026, 12, 31))
        b.journal(self.root, "daily", day)
        b.journal(self.root, "daily", date(2027, 1, 2))
        week = "\n".join(b.context(self.root, "week", day))
        month = "\n".join(b.context(self.root, "month", day))
        self.assertIn("2026-12-31.md", week)
        self.assertNotIn("2026-12-31.md", month)
        self.assertNotIn("2027-01-02.md", week)
        self.assertIn("2026-W53.md", month)

    def test_keep_human_text_and_other_workflows(self):
        path = b.journal(self.root, "daily", DAY)
        original = path.read_text(encoding="utf8").replace("## Morning brief", "## Morning brief\nGhi tay")
        path.write_bytes(original.replace("\n", "\r\n").encode())
        for key in ("morning", "evening", "learn"):
            b.record(self.root, key, DAY, "Kết quả " + key)
        b.record(self.root, "morning", DAY, "Đã cập nhật")
        b.record(self.root, "morning", DAY, "Đã cập nhật")
        self.assertEqual(b.journal(self.root, "daily", DAY), path)
        text = path.read_bytes().decode()
        self.assertIn("\r\n", text)
        self.assertIn("Ghi tay", text)
        self.assertIn("Kết quả evening", text)
        self.assertIn("Kết quả learn", text)
        self.assertNotIn("Kết quả morning", text)
        self.assertEqual(text.count("Đã cập nhật"), 1)

    def test_protect_edited_report(self):
        path = b.record(self.root, "week", DAY, "Tổng hợp cũ")
        edited = path.read_bytes().replace("Tổng hợp cũ".encode(), "Sửa bằng tay".encode())
        path.write_bytes(edited)
        with self.assertRaises(ValueError):
            b.record(self.root, "week", DAY, "Nội dung mới")
        self.assertEqual(path.read_bytes(), edited)
        for bad in ("", "## Mục mới", "%% sb:week %%"):
            with self.assertRaises(ValueError):
                b.record(self.root, "month", DAY, bad)
        self.assertFalse(b.journal_path(self.root, "monthly", DAY).exists())

    def test_journal_missing_section(self):
        path = b.journal(self.root, "daily", DAY)
        path.write_bytes(b"Personal note")
        with self.assertRaises(ValueError):
            b.record(self.root, "morning", DAY, "Test")
        self.assertEqual(path.read_bytes(), b"Personal note")

    def test_find_vietnamese_and_scope(self):
        b.create(self.root / b.KNOWLEDGE / "Test.md", "---\naliases:\n  - Tính lũy đẳng\n---\n[[Sample]]")
        b.create(self.root / b.ARCHIVE / "Tính lũy đẳng.md", "Cũ")
        b.create(self.root / b.TEMPLATES / "Sample.md", "Tính lũy đẳng")
        b.create(self.root / ".obsidian" / "Tính lũy đẳng.md", "hidden")
        found = b.find(self.root, "tinh luy dang")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0][-1], ["Sample"])
        self.assertEqual(len(b.find(self.root, "tính lũy đẳng", archive=True)), 2)
        self.assertEqual(b.find(self.root, "xyzunknown"), [])

    def test_brief_keeps_rank_and_source_line(self):
        for i in range(6):
            b.create(self.root / b.KNOWLEDGE / f"Note{i}.md",
                     "---\nsource: https://example.org/rabbitmq\n---\n\n"
                     + "a " * 90 + ". RabbitMQ có thể giao lại. " + "b " * 90 + "[[Other]]")
        full = b.find(self.root, "RabbitMQ")
        brief = b.find(self.root, "RabbitMQ", brief=True)
        self.assertEqual((len(full), len(brief)), (5, 3))
        self.assertEqual([row[:2] for row in brief], [row[:2] for row in full[:3]])
        self.assertEqual(brief[0][2:], (5, "RabbitMQ có thể giao lại.", []))
        self.assertEqual(full[0][-1], ["Other"])
        self.assertEqual(len(b.find(self.root, "RabbitMQ", brief=True, limit=4)), 4)
        with self.assertRaises(ValueError):
            b.find(self.root, "RabbitMQ", limit=-1)

    def test_brief_long_line_and_alias(self):
        b.create(self.root / "Note.md", "---\naliases: [Chống trùng]\n---\n"
                 + "ví dụ " * 80 + "Lũy đẳng " + "phần sau " * 80)
        match = b.find(self.root, "luy dang", brief=True)[0]
        self.assertEqual(match[2], 4)
        self.assertIn("Lũy đẳng", match[3])
        self.assertLessEqual(len(match[3]), 120)
        self.assertEqual(b.find(self.root, "chong trung", brief=True)[0][2], 2)

    def test_guide_only_selected_workflow(self):
        manual = self.root / "09 - System/Workflows.md"
        part = "## 02 · Xử lý Inbox\n\nĐọc ghi chú."
        b.create(manual, "Mở đầu\n## 01 · Sáng\nLịch\n" + part + "\n\n## Chung\nKhác")
        self.assertEqual(b.workflow_guide(self.root, "inbox"), part)
        with self.assertRaises(ValueError):
            b.workflow_guide(self.root, "week")

    def test_brief_reports_omitted_items(self):
        out = io.StringIO()
        with redirect_stdout(out):
            b.print_items([f"item-{i}" for i in range(8)], brief=True)
        self.assertIn("item-4", out.getvalue())
        self.assertNotIn("item-5", out.getvalue())
        self.assertIn("còn 3 mục", out.getvalue())

    def test_check_headings_views_missing_and_duplicates(self):
        b.create(self.root / "Home.md", "[[Note#Thử|alias]]\n![[Table.base#View]]\n`[[No]]`\n[[#Mục]]\n## Mục\n")
        b.create(self.root / "Note.md", "## Thử\n")
        b.create(self.root / "Table.base", "views:\n  - type: table\n    name: View\n")
        self.assertEqual(list(b.check(self.root)), [])
        b.create(self.root / "Copy" / "Note.md", "[[Missing]]\n[[Table.base#Wrong]]")
        issues = " ".join(b.check(self.root))
        for word in ("Trùng tên", "Missing", "Wrong"):
            self.assertIn(word, issues)

    def test_review_dates(self):
        for title, when in [("due", DAY), ("future", date(2026, 12, 17))]:
            b.create(self.root / b.KNOWLEDGE / f"{title}.md", f"---\ntype: concept\nreview: {when}\n---\n")
        result = "\n".join(b.context(self.root, "learn", DAY))
        self.assertIn("due.md", result)
        self.assertNotIn("future.md", result)
        self.assertTrue(any("nguồn" in item for item in b.gaps(self.root)))
