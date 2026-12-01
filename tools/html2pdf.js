// שימוש: node tools/html2pdf.js <input.html> <output.pdf>
// אם בדף יש <meta name="runfoot" content="..."> - הטקסט מודפס בתחתית כל עמוד, עם מספר העמוד.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [, , input, output] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input));
  const foot = await page.evaluate(() => {
    const m = document.querySelector('meta[name="runfoot"]');
    return m ? m.content : '';
  });
  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const opts = { path: output, format: 'A4', printBackground: true, preferCSSPageSize: true };
  if (foot) {
    opts.displayHeaderFooter = true;
    opts.headerTemplate = '<span></span>';
    opts.footerTemplate =
      '<div dir="rtl" style="width:100%;margin:0 14mm;font-family:Liberation Sans,DejaVu Sans,sans-serif;' +
      'font-size:8.5pt;color:#1f3a8a;border-top:1px solid #c7d2ea;padding-top:3px;display:flex;justify-content:space-between">' +
      '<span><b>' + esc(foot) + '</b></span>' +
      (process.env.NO_LOCAL_PAGES ? '' : '<span>עמוד <span class="pageNumber"></span> מתוך <span class="totalPages"></span></span>') + '</div>';
  }
  await page.pdf(opts);
  await browser.close();
})();
