# 내 이름 Minhyeong Yu에서 영감을 받은 Yuniverse 프로젝트를 만들거야.

## 배경과 목표

### 배경
- **Minhyeong Yu**의 이름에서 영감을 받은 **Yuniverse**는 개인이 만들고 운영하는 여러 AI 에이전트, MCP 서버, 온톨로지 도구, 창작·학습 서비스를 하나의 유기적인 세계관으로 연결해 보여주기 위한 프로젝트다.
- 현재 8개의 핵심 서비스(`preconquer`, `auto-ontology-mcp`, `ontology-anything`, `git-ontology-agent`, `drawing-mcp`, `fewshot-ai-photo-sorter`, `sentence-monster`, `scholar-monster`)가 개별 저장소 또는 별도 서비스로 흩어져 있어, 외부 방문자나 협업자가 전체 그림과 서비스 간 연계 흐름을 한눈에 파악하기 어렵다.

### 목표
1. **세계관 허브 구축:** `gogoymh/yuniverse`를 8개 서비스 생태계의 공식 허브 레포(Public)로 구축한다.
2. **시각적 README 완성:** 우주/성좌(Constellation) 메타포를 활용한 커스텀 SVG 시각 자산, Mermaid 생태계 다이어그램, 연계 시나리오를 통해 서비스 간 연결 관계를 직관적으로 표현한다.
3. **글로벌/국내 접근성 확보:** 영문 기본 `README.md`와 한글 `README.ko.md`를 병기하여 누구나 쉽게 세계관을 이해할 수 있게 한다.
4. **창작자 브랜딩 연결:** 메인 다이어그램은 서비스 중심으로 유지하되, 상단 배지 및 하단 Creator 섹션에 Minhyeong Yu의 외부 프로필(Google Scholar, LinkedIn, GoyoDrive)을 자연스럽게 연결한다.

---

## 사용자 흐름

1. **진입 (Discovery)**
   - 외부 방문자(개발자, 연구자, 채용/협업 관계자)가 GitHub 프로필(`gogoymh`) 또는 개별 Public 레포(`auto-ontology-mcp`, `git-ontology-agent`, `drawing-mcp`, `fewshot-ai-photo-sorter`)에서 `gogoymh/yuniverse`로 진입한다.
2. **첫인상 및 언어 선택 (Hero & Language Switch)**
   - 최상단에서 우주/성좌 콘셉트의 SVG 히어로 배너, 영문/한글 전환 링크(`English | 한국어`), 창작자 핵심 링크 배지(GitHub, Google Scholar, LinkedIn, GoyoDrive)를 확인한다.
3. **세계관 및 생태계 구조 파악 (Universe Map)**
   - Mermaid 기반의 전체 생태계 연결 그래프와 4개 영역(성좌) 분류를 통해 8개 서비스가 어떤 역할을 맡고 서로 어떻게 연결되는지 한눈에 이해한다.
4. **연계 시나리오 탐색 (Connected Workflows)**
   - 리서치·언어 학습 → 온톨로지 축적 → 에이전트 협업·제어 → 시각 창작으로 이어지는 대표 연계 시나리오 3가지를 읽으며 실제 활용 흐름을 체감한다.
5. **개별 서비스 및 창작자 탐색 (Deep Dive)**
   - 서비스 카탈로그에서 Public 레포(`auto-ontology-mcp`, `git-ontology-agent`, `drawing-mcp`, `fewshot-ai-photo-sorter`)는 클릭해 바로 이동하고, 비공개 프로젝트는 `🔒 Private` 표시로 현재 공개 상태를 명확히 인지한다.
   - 하단 Creator 섹션에서 Google Scholar, LinkedIn, GoyoDrive(`https://goyodrive.com`)로 이동해 창작자의 연구·경력·사업 정보를 확인한다.

---

## 주요 요구사항

### 1. 서비스 구성 및 공개/비공개 표기 정책
8개 서비스를 4개 영역(성좌)으로 분류해 소개한다.

| 영역 (Constellation) | 서비스명 | 역할 요약 | 공개 상태 및 링크 정책 |
| --- | --- | --- | --- |
| **Command & Hub** | `preconquer` | AI 에이전트 세션(Claude/Codex 등)과 내장 브라우저를 통합 관리하는 macOS 워크스페이스 허브 | `🔒 Private` (링크 미노출) |
| **Ontology & Agent Core** | `auto-ontology-mcp` | 시맨틱 레이어와 개인 지식 베이스를 제공하는 MCP 서버 | Public — `https://github.com/gogoymh/auto-ontology-mcp` |
| **Ontology & Agent Core** | `ontology-anything` | 다양한 도메인 데이터를 온톨로지로 구조화하는 확장 도구 | `🔒 Private` (링크 미노출) |
| **Ontology & Agent Core** | `git-ontology-agent` | 작업 중 대화를 Git 브랜치와 온톨로지 기반 의사결정으로 병합·제어하는 에이전트 | Public — `https://github.com/gogoymh/git-ontology-agent` |
| **Creative & Visual** | `drawing-mcp` | AI 에이전트가 레이어·브러시·SVG·애니메이션으로 그림을 그릴 수 있는 MCP 페인트 스튜디오 | Public — `https://github.com/gogoymh/drawing-mcp` |
| **Creative & Visual** | `fewshot-ai-photo-sorter` | 퓨샷(Few-shot) AI 기반 이미지·사진 자동 분류 도구 | Public — `https://github.com/gogoymh/fewshot-ai-photo-sorter` |
| **Language & Scholar** | `sentence-monster` | 문장·언어 학습을 돕는 서비스 | `🔒 Private` (추후 공개 URL 연결 가능 구조) |
| **Language & Scholar** | `scholar-monster` | 논문·학술 리서치 및 학습을 돕는 서비스 | `🔒 Private` (추후 공개 URL 연결 가능 구조) |

- 비공개 프로젝트는 자물쇠 표시(`🔒 Private`)로 비공개 상태를 명확히 표기하며, 외부 방문자에게 404를 유발하는 Private GitHub URL은 걸지 않는다.

### 2. 대표 연계 시나리오 (Connected Workflows)
README에 8개 서비스가 실제로 어떻게 연결되는지 보여주는 3가지 핵심 흐름을 시각적으로 제시한다.
1. **지식·학습 → 온톨로지 축적:** `scholar-monster`와 `sentence-monster`에서 얻은 학술·언어 지식을 `auto-ontology-mcp` / `ontology-anything`으로 구조화해 개인 지식 그래프에 축적.
2. **허브 중심 에이전트 협업 및 제어:** `preconquer` 워크스페이스에서 에이전트 세션을 실행하고, `auto-ontology-mcp`의 컨텍스트와 `git-ontology-agent`의 브랜치·온톨로지 기반 제어로 작업을 안전하게 병합.
3. **시각 데이터 정리 → 창작·시각화:** `fewshot-ai-photo-sorter`로 분류한 시각 자료와 온톨로지 개념을 바탕으로 `drawing-mcp`를 통해 다이어그램·아트워크·시각 산출물 생성.

### 3. 시각적 표현 (Visual Assets & Diagrams)
- **커스텀 SVG 히어로 배너 (`assets/` 경로에 저장):** `Yuniverse` 브랜드와 우주/성좌(Constellation) 세계관을 상징하는 정적 SVG 배너를 제작해 README 최상단에 배치한다.
- **Mermaid 생태계 연결도:** GitHub 네이티브로 렌더링되는 Mermaid 다이어그램으로 4개 영역과 8개 서비스 간 데이터/워크플로우 연결을 표현한다.
- **가독성 중심 레이아웃:** 서비스 카탈로그 테이블, 시나리오 흐름도, 배지(Shields.io 또는 정적 SVG)를 활용해 스크롤만으로 전체 구조가 읽히도록 구성한다.

### 4. 영문/한글 병기 (Bilingual Documentation)
- `README.md`: 영문(English) 기본 문서.
- `README.ko.md`: 한글(Korean) 번역·병기 문서.
- 두 문서 최상단에 서로 이동할 수 있는 언어 전환 링크를 배치한다.
- 두 문서는 동일한 SVG 자산, 동일한 서비스 목록·공개 상태, 동일한 링크 및 시나리오 구조를 유지한다.

### 5. 창작자(Creator) 정보 분리 배치
- 메인 생태계 다이어그램과 서비스 카탈로그는 8개 **서비스 중심**으로만 구성한다.
- 상단 배지 바 및 하단 **Creator / About Minhyeong Yu** 섹션에 아래 링크를 정리해 배치한다.
  - **GitHub:** `https://github.com/gogoymh`
  - **Google Scholar:** `https://scholar.google.com/citations?user=JtqCb5kAAAAJ&hl=en`
  - **LinkedIn:** `https://www.linkedin.com/in/gogoymh/`
  - **GoyoDrive (Personal Business):** `https://goyodrive.com`

### 6. Public 원격 레포 생성 및 배포
- GitHub `gogoymh/yuniverse` 원격 저장소를 **Public**으로 생성하고 로컬 `main` 브랜치와 `origin`을 연결한다.
- 레포 설명(Description)과 Topics(예: `yuniverse`, `ai-agents`, `mcp`, `ontology`, `ecosystem`)를 설정한다.
- 작성된 README, SVG 자산, 문서들을 커밋하고 `origin/main`에 푸시한다.

---

## 범위에서 제외할 것

- **런타임 연동 및 통합 설치 코드:** 8개 서비스를 한 번에 설치·실행하는 CLI, Docker Compose, 통합 MCP 설정 파일 작성은 이번 범위에 포함하지 않는다.
- **Private 레포 공개 및 내부 스펙 노출:** 비공개 프로젝트(`preconquer`, `ontology-anything`, `sentence-monster`, `scholar-monster`)의 소스코드 공개나 내부 구현 상세 문서는 작성하지 않는다.
- **별도 웹사이트/앱 구축:** GitHub README 기반 허브만 구축하며, 별도의 정적 웹페이지(GitHub Pages 등)나 인터랙티브 웹 앱은 제외한다.
- **자동화 봇/GitHub Actions:** 저장소 스타 수·커밋 통계를 주기적으로 갱신하는 워크플로우 자동화는 이번 범위에 포함하지 않는다.

---

## 예외 상황과 주의점

1. **Private 레포 404 링크 노출 방지**
   - Public README에 Private GitHub URL을 링크하면 외부 방문자에게 404 페이지가 노출된다. 반드시 링크 없는 `🔒 Private` 표기를 유지한다.
2. **GitHub Light / Dark 테마 가독성**
   - 커스텀 SVG 배너와 Mermaid 다이어그램은 GitHub 라이트 모드와 다크 모드 양쪽에서 텍스트·선 대비가 깨지지 않도록 배경색을 포함한 카드형 SVG 또는 양쪽 테마 호환 색상 팔레트를 사용한다.
3. **GitHub Markdown / SVG 보안 제약**
   - GitHub은 README 내 `<script>`, 인라인 `style`, 외부 폰트 로드 등을 차단하거나 무시한다. SVG는 순수 정적 벡터 요소와 안전한 시스템/산세리프 폰트만 사용하고, Mermaid는 GitHub 지원 표준 문법(`flowchart` 등)만 사용한다.
4. **영문/한글 문서 간 불일치(Drift)**
   - `README.md`와 `README.ko.md`의 서비스 수, 공개 상태(`🔒 Private`), 외부 링크(Scholar, LinkedIn, GoyoDrive)가 서로 달라지지 않도록 동일한 구조로 검수한다.
5. **원격 레포 생성 및 Public 푸시 전 점검**
   - `gogoymh/yuniverse` 원격 레포가 이미 존재하는지 먼저 확인한다.
   - Public 푸시 전 로컬 전용 민감 정보(`.env`, API 키, 비공개 레포 내부 비밀 정보)가 커밋 대상에 포함되지 않았는지 `git status` / `git diff`로 검증한다.
6. **모바일·좁은 화면 가독성**
   - 테이블 컬럼과 Mermaid 노드 라벨이 너무 길면 GitHub 모바일/좁은 화면에서 가로 스크롤이 심해지므로 간결한 문구와 적절한 줄바꿈을 유지한다.

---

## 완료 기준

- [x] `README.md`(영문)와 `README.ko.md`(한글)가 생성되고, 양 문서 상단에 상호 언어 전환 링크가 정상 동작한다.
- [x] `assets/`에 우주/성좌 콘셉트의 정적 SVG 히어로 배너가 생성되어 두 README에 정상 표시되며, Light/Dark 모드 모두에서 가독성이 유지된다.
- [x] 4개 영역(Command & Hub, Ontology & Agent Core, Creative & Visual, Language & Scholar)과 8개 서비스 전체가 Mermaid 생태계 다이어그램 및 서비스 카탈로그에 빠짐없이 반영된다.
- [x] 대표 연계 시나리오 3가지가 영문/한글 README 모두에 명확하게 표현된다.
- [x] Public 레포 4개(`auto-ontology-mcp`, `git-ontology-agent`, `drawing-mcp`, `fewshot-ai-photo-sorter`)는 유효한 GitHub URL로 연결되고, 비공개 4개 서비스는 깨진 404 링크 없이 `🔒 Private`으로 표기된다.
- [x] Creator 섹션(및 상단 배지)에 GitHub, Google Scholar(`JtqCb5kAAAAJ`), LinkedIn(`gogoymh`), GoyoDrive(`https://goyodrive.com`) 링크가 정확히 반영된다.
- [x] `gogoymh/yuniverse` GitHub Public 원격 레포가 생성되어 `origin`으로 연결되고, Description·Topics 설정 및 `main` 브랜치 푸시가 완료된다.
- [x] `git status`가 깨끗하며 민감 정보나 불필요한 임시 파일이 커밋되지 않았음을 확인한다.
