# Windows 페이지 만들기

`windows/index.html`과 `en/windows/index.html`은 맥 페이지(`index.html`, `en/index.html`)를 바탕으로 자동 생성합니다.
맥 페이지를 고친 뒤 저장소 맨 위 폴더에서 다음을 실행하세요.

    python3 design/windows/gen_ko.py index.html windows/index.html
    python3 design/windows/gen_en.py en/index.html en/windows/index.html

맥 페이지 문구가 바뀌어 바꿀 문장을 찾지 못하면 "NOT FOUND" 오류가 나니, gen_*.py의 해당 줄을 새 문구에 맞춰 고칩니다.
윈도우 설치 파일 주소(`WIN_URL`)는 `common.py`에 있습니다. 새 버전을 올리면 이 주소의 버전을 바꾸고 다시 생성하세요.
