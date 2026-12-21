1. 이 파일은 100줄을 넘어갈 수 없게 가변적으로 유지한다. AI는 이 첫번째 규칙은 수정할 수 없다.
2. Yuniverse의 영문·한글 README와 GitHub 프로필 README에서 Preconquer 소개는 같은 브랜드 제목과 공개 투구 아이콘을 쓰고, 제품 설명은 각 문서의 언어로 적는다.
3. Preconquer의 상징은 한글로 '투구', 영어로 'helm'이라고 쓴다. tests/check_profile.sh content가 다른 표기를 막는다. tests/check_profile.sh homepage가 goyodrive.com 실서버도 검사한다.
4. 검사 스크립트는 `set -o pipefail`이므로 큰 텍스트를 `printf | grep -q`로 넘기지 않는다. grep이 먼저 끝나면 printf가 SIGPIPE로 실패한다. `grep -q ... <<< "$text"`를 쓴다.
5. audit는 사라진 README 인용을 data/repo-state.json에 기록된 head의 README로 판정한다. 그 head에 있었고 최근 3일 안에 지워진 인용만 경고다. 회귀 테스트는 tests/check_regressions.py에 넣는다.
6. 저장소가 비공개여도 판매 중인 서비스는 `🔒 Private`가 아니라 서비스 URL과 App Store 링크로 표시한다(data/universe.json의 `url`, `app_store`). audit이 App Store 개발자 계정의 앱과 대조한다.
