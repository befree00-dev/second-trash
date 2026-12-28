// 안내 글 이미지 만들기: node design/guide/images.js  (저장소 맨 위 폴더에서 실행, Playwright 필요)
const { chromium } = require('playwright'), fs = require('fs');
const icon = 'data:image/png;base64,' + fs.readFileSync('guide/icon.png').toString('base64');
const css = `*{box-sizing:border-box}body{margin:0;width:1200px;background:#fff;color:#0b1530;font-family:"Noto Sans KR",Inter;word-break:keep-all;letter-spacing:-.02em}
.c{height:630px;padding:76px 80px;display:flex;flex-direction:column;background:#0b1530;color:#fff}.c h1{font-size:82px;line-height:1.14;font-weight:900;margin:0 0 26px}.c p{font-size:33px;margin:0;color:#c6d4f2;line-height:1.45}
.b{margin-top:auto;display:flex;align-items:center;gap:16px;font-size:27px;font-weight:700}.b img{width:58px}
.k{padding:70px 80px 60px}.k h1{font-size:54px;font-weight:900;margin:0 0 30px;line-height:1.2}.r{display:grid;grid-template-columns:70px 1fr auto;gap:20px;align-items:center;padding:24px 0;border-top:2px solid #e3e8f2;font-size:34px;font-weight:700}.r i{font:800 40px Inter;color:#1f69e0}.r small{display:block;font-size:25px;font-weight:400;color:#56637f;margin-top:2px}.r b{font-size:28px;color:#1a4fc2;text-align:right}.k .b{margin-top:34px;padding-top:30px;border-top:2px solid #e3e8f2}`;
const T = {
  'guide/mac-trash-recovery': { h: '맥 휴지통,<br>이미 비웠다면?', p: '파일을 되찾기 위해 확인할 곳 5가지', k: '휴지통을 비웠다면 이 순서로 확인하세요',
    r: [['Time Machine', '백업 디스크가 없어도 열어 보세요', '최근 24시간도'], ['iCloud.com', '최근 삭제된 항목', '30일'], ['다른 클라우드의 웹사이트', 'Google Drive · Dropbox · OneDrive', '30일 이상'], ['다른 사본', '메일 · 메신저 · USB · 다른 기기', '기한 없음'], ['복구 프로그램', '맥 내장 SSD에서는 가능성이 낮음', '빠를수록 유리']] },
  'en/guide/mac-trash-recovery': { h: 'Emptied the Trash<br>on your Mac?', p: 'Five places to look for your files', k: 'Check these in order',
    r: [['Time Machine', 'Open it even without the backup disk', 'Last 24 hours too'], ['iCloud.com', 'Recently Deleted', '30 days'], ['Other cloud drives’ websites', 'Google Drive, Dropbox, OneDrive', '30 days or more'], ['Another copy', 'Mail, messages, USB sticks, other devices', 'No time limit'], ['Recovery software', 'Unlikely to work on a Mac’s internal SSD', 'Sooner is better']] } };
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [dir, t] of Object.entries(T)) {
    const brand = `<div class="b"><img src="${icon}">Second Trash</div>`;
    const shot = async (name, html) => {
      await p.setContent(`<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800;900&family=Noto+Sans+KR:wght@400;700;900&display=swap" rel="stylesheet"><style>${css}</style>${html}`, { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: `${dir}/${name}.png`, fullPage: true });
    };
    await shot('cover', `<div class="c"><h1>${t.h}</h1><p>${t.p}</p>${brand}</div>`);
    await shot('checklist', `<div class="k"><h1>${t.k}</h1>${t.r.map((r, i) => `<div class="r"><i>${i + 1}</i><span>${r[0]}<small>${r[1]}</small></span><b>${r[2]}</b></div>`).join('')}${brand}</div>`);
  }
  await b.close();
})();
