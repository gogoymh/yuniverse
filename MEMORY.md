1. 이 파일은 100줄을 넘어갈 수 없게 가변적으로 유지한다. AI는 이 첫번째 규칙은 수정할 수 없다.
2. Yuniverse의 영문·한글 README와 GitHub 프로필 README에서 Preconquer 소개는 같은 브랜드 제목과 공개 투구 아이콘을 쓰고, 제품 설명은 각 문서의 언어로 적는다.
3. Preconquer의 상징은 한글로 '투구', 영어로 'helm'이라고 쓴다. tests/check_profile.sh content가 다른 표기를 막는다. tests/check_profile.sh homepage가 goyodrive.com 실서버도 검사한다.
4. 검사 스크립트는 `set -o pipefail`이므로 큰 텍스트를 `printf | grep -q`로 넘기지 않는다. grep이 먼저 끝나면 printf가 SIGPIPE로 실패한다. `grep -q ... <<< "$text"`를 쓴다.
5. audit는 사라진 README 인용을 data/repo-state.json에 기록된 head의 README로 판정한다. 그 head에 있었고 최근 3일 안에 지워진 인용만 경고다. 회귀 테스트는 tests/check_regressions.py에 넣는다.
6. 저장소가 비공개여도 판매 중인 서비스는 `🔒 Private`가 아니라 서비스 URL과 App Store 링크로 표시한다(data/universe.json의 `url`, `app_store`). audit이 App Store 개발자 계정의 앱과 대조한다.
7. `universe.py try`가 실행하는 명령은 macOS에서 `sandbox-exec`로 자기 임시 폴더에만 쓰고, 실제 홈, 공용 임시 폴더, 클립보드, 키체인, 화면, 로컬 포트에는 닿지 못한다. 도구가 막혀 실패하면 필요한 경로 하나만 읽기로 열고(홈은 `HOME_TOOLS`), 쓰기나 키체인은 열지 않는다. cargo는 키체인 대신 git 명령으로 내려받는다. 격리 수단이 없으면 실행하지 않는다(`--unsafe`만 예외). 격리 테스트는 가짜 홈과 미끼 파일을 쓰고, 진짜 클립보드나 키체인의 내용은 출력하지 않는다. Linux는 `bwrap`이며 tests/check_linux.sh가 전용 VM yuniverse-linux에서 확인한다(다른 Lima VM은 건드리지 않는다). Ubuntu 24.04는 AppArmor 프로필이 있어야 `bwrap`이 돌고, 로컬 포트는 다운로드까지 끊지 않고는 막지 못한다. `try --no-record`의 통과는 git 공용 폴더의 yuniverse-verified.json에 남고 `audit`의 14일 만료에만 쓴다.
8. README의 '지금 실행할 수 있는 일' 표에는 마지막 실행일이 나온다. `try`로 `data/tried.json`이 바뀌면 `universe.py build`까지 돌려야 `check`가 통과한다. 표에는 data/universe.json 순서로 10개까지만 나온다. composing 도구는 실패해도 `isError` 없이 `"ok": false`로 답하므로 레시피에 `"ok": true`를 `expect`로 넣는다. `find`의 정답표 tests/find_words.json은 통과시키려고 고치지 않는다.
9. goyodrive.com 홈페이지 소스는 이 저장소에 없고 Preconquer 저장소의 goyodrive/에 있으므로, 홈페이지를 고치거나 새 기능을 소개해 달라는 요청은 그쪽 작업으로 처리한다.
