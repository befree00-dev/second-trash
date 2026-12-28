import re, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
ic = icon_src(s)
R = [
 ('<title>Second Trash — Mac의 두 번째 휴지통</title>', '<title>Second Trash for Windows — Windows의 두 번째 휴지통</title>'),
 ('되돌리는 Mac 앱. 무료 1GB, Pro 10GB.', '되돌리는 Windows 앱. 휴지통을 비우거나 Shift+Delete로 지운 파일도 복구. 무료 1GB, Pro 10GB.'),
 ('<link rel="alternate" hreflang="ko" href="https://befree00-dev.github.io/second-trash/">', '<link rel="alternate" hreflang="ko" href="https://befree00-dev.github.io/second-trash/windows/">'),
 ('<link rel="alternate" hreflang="en" href="https://befree00-dev.github.io/second-trash/en/">', '<link rel="alternate" hreflang="en" href="https://befree00-dev.github.io/second-trash/en/windows/">'),
 ('<a class="plat" href="windows/">Windows</a>\n  <a class="lang" href="en/" hreflang="en" lang="en">English</a>', '<a class="plat" href="../">Mac</a>\n  <a class="lang" href="../en/windows/" hreflang="en" lang="en">English</a>'),
 ('<h1>휴지통을 비워도, <span>파일은 제자리로.</span></h1>', '<h1>휴지통을 비워도, <span>파일은 제자리로.</span></h1>'),
 ('Second Trash는 Mac의 두 번째 휴지통입니다. 휴지통에 들어온 파일을 원래 경로와 함께 따로 보관해 두었다가, 필요할 때 클릭 한 번으로 원래 폴더에 되돌려 놓습니다.',
  'Second Trash는 Windows의 두 번째 휴지통입니다. 휴지통에 들어온 파일을 원래 경로와 함께 따로 보관해 두었다가, 필요할 때 클릭 한 번으로 원래 폴더에 되돌려 놓습니다. OneDrive·Google Drive에서 지운 파일도, Shift+Delete로 바로 지운 파일도 지켜 줍니다.'),
 ('<div class="cta"><a class="btn dl" href="#price">Mac용 무료 다운로드</a><a class="btn ghost" href="windows/">Windows용 다운로드</a></div>',
  '<div class="cta"><a class="btn dl" href="#price">Windows용 무료 다운로드</a><a class="btn store" hidden href="#">Microsoft Store에서 받기</a><a class="btn ghost" href="../">Mac용 다운로드</a></div>'),
 ('<div class="hd"><span>최근 삭제한 파일</span><span>누르면 복구</span></div>', '<div class="hd"><span>최근 삭제한 파일</span><span>누르면 복구</span></div>'),
 ('<span>보관함 열기 <kbd>⌘O</kbd></span>', '<span>보관함 열기…</span>'),
 ('<b>사업계획서_최종.key 복구됨</b><small>~/Documents/2026 기획</small>', '<b>사업계획서_최종.pptx 복구됨</b><small>문서\\2026 기획</small>'),
 ('<small>즐겨찾기</small><div>최근 항목</div><div>응용 프로그램</div><div>데스크탑</div><div class="on">문서</div><div>다운로드</div><small>위치</small><div>iCloud Drive</div>',
  '<small>홈</small><div>바탕 화면</div><div>다운로드</div><div class="on">문서</div><div>사진</div><small>클라우드</small><div>OneDrive</div><div>Google Drive (G:)</div>'),
 ('디스크 흔적을 뒤지는 방식이라 SSD와 APFS 환경에서는 금방 지워져 버립니다.', '디스크 흔적을 뒤지는 방식이라 SSD(TRIM) 환경에서는 금방 지워져 버립니다.'),
 ('복구 후 Finder에서 바로 보여 줍니다.', '복구 후 탐색기에서 바로 보여 줍니다.'),
 ('메뉴 막대에서 파일 이름을 누르면 끝. 스캔도 설정도 없습니다.', '작업 표시줄 아이콘에서 파일 이름을 누르면 끝. 스캔도 설정도 없습니다.'),
 ('로그인할 때 자동으로 켜져 조용히 지켜봅니다.', 'Windows를 켤 때 자동으로 시작해 조용히 지켜봅니다.'),
 ('<span>1</span>Finder에서 삭제</h3><p>평소처럼 파일을 휴지통으로 옮깁니다.', '<span>1</span>탐색기에서 삭제</h3><p>평소처럼 Delete 키로 파일을 휴지통에 넣습니다.'),
 ('원래 위치를 기록하고 보관함에 복제합니다. APFS 복제라 공간을 두 배로 쓰지 않습니다.', '원래 위치를 기록하고 보관함에 한 부 복사합니다. 모든 드라이브와 USB의 휴지통을 지켜봅니다.'),
 ('<h3>설치하고 권한 켜기</h3><p>처음 실행하면 안내 창이 뜹니다. 시스템 설정의 "전체 디스크 접근 권한"에서 Second Trash를 켭니다.</p>',
  '<h3>설치하기</h3><p>SecondTrash-Setup.exe를 실행하면 끝입니다. 관리자 권한도, 따로 켤 설정도 없습니다. "Windows의 PC 보호" 창이 뜨면 "추가 정보 → 실행"을 누르세요.</p>'),
 ('<p>Finder에서 파일을 휴지통에 넣고 비웁니다. 메뉴 막대 아이콘에 보관된 개수와 사용 용량이 표시됩니다.</p>', '<p>탐색기에서 파일을 휴지통에 넣고 비웁니다. 작업 표시줄 오른쪽 아이콘에 보관된 개수와 사용 용량이 표시됩니다.</p>'),
 ('<p>메뉴 막대에서 최근 지운 파일을 고르거나, "보관함 열기"(<kbd>⌘O</kbd>)에서 이름이나 원래 위치로 검색해 더블클릭합니다.</p>', '<p>작업 표시줄 아이콘에서 최근 지운 파일을 고르거나, "보관함 열기"에서 이름이나 원래 위치로 검색해 더블클릭합니다. 목록 보기와 사진 미리보기가 있는 아이콘 보기를 고를 수 있습니다.</p>'),
 ('<b>요구사항</b> · macOS 13 Ventura 이상, Apple 실리콘과 Intel Mac 모두 지원.', '<b>요구사항</b> · Windows 10·11 (64비트). 설치 파일 하나로 끝나며 .NET 등을 따로 설치할 필요가 없습니다.'),
 ('<a class="btn dl" href="#">무료 다운로드 (DMG)</a>', '<a class="btn dl" href="#">무료 다운로드 (설치 파일)</a>'),
 ('<li>휴지통을 거치지 않고 즉시 삭제한 파일도 보관</li>', '<li>Shift+Delete로 휴지통을 거치지 않고 지운 파일도 보관</li>'),
 ('라이선스 키를 메뉴 막대의 "⭐ Pro로 업그레이드 → 라이선스 키 입력"에 붙여 넣으세요.', '라이선스 키를 작업 표시줄 아이콘 메뉴의 "⭐ Pro로 업그레이드 → 라이선스 키 입력"에 붙여 넣으세요. Mac에서 산 키도 그대로 쓸 수 있습니다.'),
 ('<p>무료로 내려받아 바로 써 보세요. macOS 13 이상, Apple 실리콘과 Intel Mac 모두 지원합니다.</p>', '<p>무료로 내려받아 바로 써 보세요. Windows 10·11(64비트)을 지원합니다.</p>'),
 ('<div class="cta"><a class="btn dl" href="#">Mac용 무료 다운로드</a><a class="btn ghost" href="windows/">Windows용 다운로드</a></div>',
  '<div class="cta"><a class="btn dl" href="#">Windows용 무료 다운로드</a><a class="btn store" hidden href="#">Microsoft Store에서 받기</a><a class="btn ghost" href="../">Mac용 다운로드</a></div>'),
 ('<span>Second Trash (세컨 휴지통) · Mac용 휴지통 보완 앱 · <a href="windows/">Windows 버전</a></span><span><a href="guide/mac-trash-recovery/">휴지통 비운 파일 복구 안내</a> · <a href="privacy.html">개인정보처리방침</a> · © 2026 Second Trash</span>', '<span>Second Trash (세컨 휴지통) · Windows용 휴지통 보완 앱 · <a href="../">Mac 버전</a></span><span><a href="../privacy.html">개인정보처리방침</a> · © 2026 Second Trash</span>'),
 ('// ▼ 판매·다운로드 주소 (여기 세 줄만 바꾸면 됩니다)\nconst DOWNLOAD_URL = "https://github.com/befree00-dev/second-trash/releases/latest/download/SecondTrash.dmg";',
  '// ▼ 판매·다운로드 주소 (여기 줄들만 바꾸면 됩니다)\n// 윈도우 설치 파일은 GitHub 릴리스 "windows-v버전"에 올립니다 (맥 DMG의 latest 링크와 섞이지 않도록)\nconst DOWNLOAD_URL = "' + WIN_URL + '";\n// Microsoft Store 주소 (심사 통과 후 넣으면 Store 버튼이 나타납니다. 예: https://apps.microsoft.com/detail/9XXXXXXXXXXX)\nconst STORE_URL = "' + STORE_URL + '";'),
 ("track('download-mac-ko')", "track('download-win-ko')"),
 ("document.querySelectorAll('a.dl').forEach(a => { a.href = DOWNLOAD_URL; });",
  "document.querySelectorAll('a.dl').forEach(a => { a.href = DOWNLOAD_URL; });\ndocument.querySelectorAll('a.store').forEach(a => { if (STORE_URL) { a.href = STORE_URL; a.hidden = false; a.addEventListener('click', () => track('store-win-ko')); } });"),
 ('["사업계획서_최종.key","~/Documents/2026 기획","복구됨","#f59e0b","done"]', '["사업계획서_최종.pptx","문서\\\\2026 기획","복구됨","#f59e0b","done"]'),
 ('["제주 여행 사진","~/Pictures/2026","3분 전","#22c55e","on pulse"]', '["제주 여행 사진","Google Drive (G:)\\\\사진","3분 전","#22c55e","on pulse"]'),
 ('["견적서_11월.pdf","~/Downloads","12분 전","#ef4444",""]', '["견적서_11월.pdf","다운로드","12분 전","#ef4444",""]'),
 ('["회의록 1128.docx","~/Desktop","어제","#3b82f6",""]', '["회의록 1128.docx","OneDrive\\\\바탕 화면","어제","#3b82f6",""]'),
 ('["프로젝트 백업.zip","~/Documents/Archive","11월 27일","#8b5cf6",""]', '["프로젝트 백업.zip","D:\\\\Archive","11월 27일","#8b5cf6",""]'),
 ('["예산안_v3.numbers","#22c55e"]', '["예산안_v3.xlsx","#22c55e"]'),
 ('["사업계획서_최종.key","#f59e0b","new"]', '["사업계획서_최종.pptx","#f59e0b","new"]'),
 ('["디자인 시안.sketch",0.35,"5일 전"]', '["디자인 시안.psd",0.35,"5일 전"]'),
 ('["발표 영상_v2.mov",2.4,"3일 전"]', '["발표 영상_v2.mp4",2.4,"3일 전"]'),
 ('["설치 파일.dmg",1.2,"1달 전"]', '["설치 파일.exe",1.2,"1달 전"]'),
 ('지운 순간의 경로를 기록해 원래 폴더의 원래 이름으로 돌아가고 Finder에서 바로 보여 줍니다.', '지운 순간의 경로를 기록해 원래 폴더의 원래 이름으로 돌아가고 탐색기에서 바로 보여 줍니다.'),
 ('"메뉴 막대에서 최근 지운 파일을 누르면 끝.', '"작업 표시줄 아이콘에서 최근 지운 파일을 누르면 끝.'),
 ('"로그인할 때 자동으로 켜져 메뉴 막대에 조용히 머뭅니다.', '"Windows를 켤 때 자동으로 시작해 작업 표시줄에 조용히 머뭅니다.'),
 ('["lock","내 Mac 안에서만","보관함은 내 Mac의 사용자 폴더 안에 있고,', '["lock","내 PC 안에서만","보관함은 내 PC의 사용자 폴더 안에 있고,'),
]
for a, b in R: s = must(s, a, b)
# advantage "disk" -> drives & cloud
s = re.sub(r'\["disk","디스크를 아껴서","[^"]*"\]', lambda m: '["disk","모든 드라이브와 클라우드 폴더까지","C:만이 아니라 D:, USB 드라이브의 휴지통도 지켜봅니다. OneDrive, Dropbox, Google Drive(G:)에서 지운 파일도 보관하고, Pro에서는 Shift+Delete로 바로 지운 파일까지 잡아냅니다."]', s, count=1)
# FAQ block
faq = '''<div class="faq">
    <details open><summary>Shift+Delete로 지운 파일도 되살릴 수 있나요?</summary><p>Pro 버전에서 됩니다. 바탕 화면, 문서, 다운로드, 사진 같은 폴더와 C: 말고 다른 하드 드라이브, OneDrive·Dropbox 폴더에서 Shift+Delete로 지운 파일을 보관합니다. NTFS 드라이브에서만 작동해서 USB 메모리(FAT/exFAT), 네트워크 드라이브, Google Drive의 G: 드라이브에서는 Shift+Delete 보관이 되지 않습니다(휴지통으로 지운 파일은 보관됩니다).</p></details>
    <details><summary>OneDrive나 Google Drive에서 지운 파일도 되나요?</summary><p>네. OneDrive, Dropbox, Google Drive(G: 드라이브 포함)에서 휴지통으로 지운 파일을 보관합니다. 단, 컴퓨터에 내려받지 않은 "온라인 전용" 파일은 내용이 없어서 보관할 수 없습니다. 이런 파일은 각 서비스의 휴지통에서 복구하세요.</p></details>
    <details><summary>"Windows의 PC 보호" 창이 떠요.</summary><p>아직 새 앱이라 Microsoft의 평판 점수가 쌓이지 않아서 뜨는 창입니다. "추가 정보 → 실행"을 누르면 설치됩니다. <a href="https://apps.microsoft.com/detail/9N5LBL9M73TC">Microsoft Store 버전</a>은 이 창 없이 설치됩니다.</p></details>
    <details><summary>파일이 외부로 전송되나요?</summary><p>아니요. 보관함은 내 PC의 사용자 폴더(%LOCALAPPDATA%\\SecondTrash) 안에 있고, 파일을 외부 서버로 보내지 않습니다. 인터넷은 Pro 라이선스 키를 확인할 때만 씁니다.</p></details>
    <details><summary>용량이 차서 지워진 파일도 되살릴 수 있나요?</summary><p>없습니다. 오래된 순서로 자동 삭제된 파일과 보관함에서 영구 삭제한 파일은 복구할 수 없으니, 중요한 파일을 자주 지운다면 용량을 넓게 잡아 두세요.</p></details>
    <details><summary>Mac과 Windows에서 같이 쓸 수 있나요?</summary><p>네. Pro 키 하나로 Mac과 Windows를 합쳐 컴퓨터 2대까지 쓸 수 있습니다. 컴퓨터를 바꿀 때는 메뉴의 "⭐ Second Trash Pro → 이 컴퓨터에서 라이선스 해제"를 누른 뒤 새 컴퓨터에서 같은 키를 입력하세요. <a href="../">Mac 버전 보기</a></p></details>
    <details><summary>지우면 보관함도 같이 지워지나요?</summary><p>제거할 때 보관함을 지울지 물어봅니다. 남겨 두면 다시 설치했을 때 그대로 이어서 쓸 수 있습니다.</p></details>
  </div>'''
s, n = re.subn(r'<div class="faq">.*?\n  </div>', lambda m: faq, s, count=1, flags=re.S)
assert n == 1
s = scene_common(s, ic, '오후 9:41<br>2026-12-02', '작업 표시줄 아이콘에서 Second Trash로 파일을 복구하는 모습')
open(out, 'w', encoding='utf-8').write(s)
print("ok", out)
