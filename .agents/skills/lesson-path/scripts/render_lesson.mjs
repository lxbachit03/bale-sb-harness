import { readFileSync } from "node:fs";
import { prepareRenderedHtml, renderPage } from "../../visual-explainer/kit/render.mjs";

const { page, counts } = JSON.parse(readFileSync(0, "utf8"));
const labels = ["Mục đích", "Ranh giới", "Thành phần", "Luồng", "Phản hồi", "Đòn bẩy"];
const bars = labels.map((label, i) =>
  `<ve-bar value="${counts[i]}">${label}</ve-bar>`).join("");
const chart = `<details class="panel">
  <summary>Phân bố câu hỏi theo sáu góc nhìn</summary>
  <figure>
    <ve-bars label="${labels.map((label,i) => label + ' ' + counts[i]).join(', ')}">${bars}</ve-bars>
    <figcaption>Số câu hỏi Level 1 cho từng góc nhìn. Chọn một góc nhìn để luyện tập trước.</figcaption>
  </figure>
</details>`;

// Preserve the legacy template for unillustrated rebuilds.
const source = '<!doctype html><html lang="vi" data-register="blueprint"><head>' +
  page.replace(/<link [^>]*https:\/\/fonts\.googleapis\.com[^>]*>\n/g, "")
    .replace("<style>", '<link rel="stylesheet" href="kit.css" data-ve-kit>\n<style>')
    .replace("</style>", "</style></head><body>")
    .replace('<div id="l1"', chart + '\n<div id="l1"') +
  "</body></html>";
const result = renderPage(source, { models: false });
if (result.errors.length || !result.kit || !result.html.includes('class="ve-bars"')) {
  throw new Error(result.errors.join("\n") || "Lesson chart missing");
}
// Lessons open offline: drop the font links that the kit adds.
const offline = result.html.replace(/<link [^>]*https:\/\/fonts\.(?:googleapis|gstatic)\.com[^>]*>\r?\n/g, "");
process.stdout.write(prepareRenderedHtml(offline));
