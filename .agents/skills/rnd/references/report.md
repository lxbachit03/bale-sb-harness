# Report skeleton

The Vietnamese report of an `rnd` study, at
`R&D/<slug>-research/reports/<Report title>.md`. The reader is the User, who decides
from it; agents read the notes. The reference example is
`R&D/graphify-research/reports/Graphify project evaluation.md`.

## Skeleton

```markdown
# <Tiêu đề: verdict dưới dạng một nhận định>

**<Target> (`owner/repo`) là <một câu nói nó là gì và làm gì>**. <Các con số chính có
ngày: tuổi, sao, phiên bản, giấy phép, người duy trì>. <Tuyên bố chính của target và
bằng chứng độc lập về nó>. <Con số của repo harness quyết định độ phù hợp>.
Khuyến nghị: **<Adopt | Pilot | Borrow | Reject>: <hành động cụ thể>**.

## <Mục 1: cách nó hoạt động, tiêu đề là một nhận định>
## <Mục 2: cài đặt, tích hợp, những gì nó ghi vào máy hoặc repo>
## <Mục 3: độ trưởng thành, giấy phép, quản trị>
## <Mục 4: tuyên bố so với kiểm chứng; các lựa chọn thay thế>
## <Mục: repo harness này, dựa trên số đo cục bộ và các mục fit>
## Kết luận
```

The middle sections follow the research questions; merge or add sections when the
questions differ. A `###` subsection holds an unresolved conflict between sources or
a side topic, such as governance under maturity.

## Writing rules

- Each `##` heading states a finding ("Cài một lệnh, tích hợp hơn 20 host, nhưng chủ
  động điều khiển agent"), not a topic ("Cài đặt").
- Bold the few facts the verdict rests on.
- Cite inline with Markdown links to the primary source, the same links as the notes.
  Keep code names, commands and file paths in backticks and in English.
- Say what is self-reported, what is independent, and what is not determined.
- The Harness section uses the step-2 figures and every fit check from `SKILL.md`
  step 4. For Pilot, give the steps, the time box, what stays off (for example no
  `install` or hook command), and the pass criterion.
- The conclusion restates the verdict, the main reason, the next step, and any
  pattern worth borrowing or guarding against.
- Follow `docs-harness/PERSONA.md` for tone.
