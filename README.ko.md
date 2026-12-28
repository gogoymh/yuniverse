<div align="center">

<img src="assets/yuniverse-banner.svg" alt="Yuniverse — AI 에이전트, 온톨로지, 창작·학습 도구의 연결된 세계관" width="100%">

<p>
  <a href="README.md">English</a> &nbsp;|&nbsp; <strong>한국어</strong>
</p>

<p>
  <a href="https://github.com/gogoymh"><img src="https://img.shields.io/badge/GitHub-gogoymh-181717?style=flat-square&logo=github" alt="GitHub"></a>
  <a href="https://scholar.google.com/citations?user=JtqCb5kAAAAJ&hl=en"><img src="https://img.shields.io/badge/Google_Scholar-Minhyeong_Yu-4285F4?style=flat-square&logo=google-scholar&logoColor=white" alt="Google Scholar"></a>
  <a href="https://www.linkedin.com/in/gogoymh/"><img src="https://img.shields.io/badge/LinkedIn-gogoymh-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://goyodrive.com"><img src="https://img.shields.io/badge/GoyoDrive-goyodrive.com-0F172A?style=flat-square&logo=google-chrome&logoColor=white" alt="GoyoDrive"></a>
</p>

</div>

---

## Yuniverse란?

**Yuniverse**는 **Minhyeong Yu**의 이름에서 영감을 받아 만든, AI 에이전트·MCP 서버·온톨로지 엔진·창작 및 학습 서비스를 하나로 연결하는 개인 생태계 허브입니다.

각 프로젝트를 따로 떨어진 도구로 두지 않고, **지식·언어 학습 → 온톨로지 구조화 → 안전한 에이전트 협업·제어 → 시각 창작 및 산출물 생성**으로 이어지는 하나의 순환 세계관으로 연결합니다.

<!-- universe:made:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

Claude Code (claude-sonnet-5-6)에 그림 아래 문장 하나씩만 주고 [drawing-mcp](https://github.com/gogoymh/drawing-mcp)로 그리게 한 결과입니다. 여러 번 실행한 것 중에서 골랐고, 저장된 파일을 고치지 않고 그대로 실었습니다.

<table>
<tr>
<td align="center" valign="top" width="33%"><img src="assets/made/logo-for-anyone-claude-1.svg" width="260" alt="노란 부엉이와 Night Owls라는 이름이 있는 남색 정사각형 로고"><br><sub>Using the drawing server of my MCP hub, design a square logo for a running club called Night Owls with its name on a layer of its own. Save it as a vector SVG in which the name is still text, and leave the saved file as it is.</sub></td>
<td align="center" valign="top" width="33%"><img src="assets/made/sticker-claude-1.png" width="260" alt="흰 테두리를 두른 초록 개구리 스티커"><br><sub>Using the drawing server of my MCP hub, make a sticker of a frog with a white outline on a transparent background. Save it as a PNG.</sub></td>
<td align="center" valign="top" width="33%"><img src="assets/made/draw-anything-claude-2.png" width="260" alt="나무에 기대어 둔 빨간 자전거"><br><sub>Using the drawing server of my MCP hub, draw a bicycle leaning against a tree and save it as a PNG.</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="assets/made/animate-anything-claude-5.gif" width="260" alt="모래 바닥 위를 헤엄치는 주황색 물고기"><br><sub>Using the drawing server of my MCP hub, animate a fish swimming in at least four frames and save it as a GIF.</sub></td>
<td align="center" valign="top" width="33%"><img src="assets/made/animate-anything-claude-4.gif" width="260" alt="불꽃이 흔들리는 흰 양초"><br><sub>Using the drawing server of my MCP hub, animate a flickering candle in at least four frames and save it as a GIF.</sub></td>
<td align="center" valign="top" width="33%"><img src="assets/made/birthday-card-claude-2.svg" width="260" alt="2단 케이크와 초 네 개를 그린 Grandpa Joe의 생일 카드"><br><sub>Using the drawing server of my MCP hub, make a birthday card for Grandpa Joe with a cake, lit candles and a birthday wish on a layer of its own. Save it as a vector SVG in which the words are still text, and leave the saved file as it is.</sub></td>
</tr>
</table>

<!-- universe:made:end -->

---

## 세계관 지도 (Universe Map)

<!-- universe:map:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  subgraph HUB["Command & Hub"]
    PRE["preconquer<br/>(워크스페이스 허브 · Live)"]
    AMC["meta-agentic-mcp<br/>(통합 MCP 허브 · Public)"]
  end

  subgraph ONT["Ontology & Agent Core"]
    subgraph TRI["Ontology Trilogy"]
      OAN["ontology-anything<br/>(I. 관계 추출 · Public)"]
      MOL["meta-ontology-lean<br/>(II. 질의 결과 비교 · Public)"]
      AOM["auto-ontology-mcp<br/>(III. MCP로 조회 · Public)"]
    end
    GOA["git-ontology-agent<br/>(브랜치·병합 에이전트 · Public)"]
  end

  subgraph SCH["Language & Scholar"]
    SCM["scholar-monster<br/>(논문·학술 리서치 · Live)"]
    SNM["sentence-monster<br/>(문장·언어 학습 · Live)"]
  end

  subgraph CRE["Creative & Visual"]
    DRW["drawing-mcp<br/>(MCP 페인트 스튜디오 · Public)"]
    CMP["composing-mcp<br/>(MCP 작곡 스튜디오 · Public)"]
    FPS["fewshot-ai-photo-sorter<br/>(퓨샷 사진 분류 · Public)"]
  end

  SCM -.->|"학술 인사이트·인용"| AOM
  SNM -.->|"언어 표현·패턴"| OAN
  OAN -->|"property_graph"| MOL
  MOL -->|"검증한 매핑과 진단 결과"| AOM
  AOM -->|"다시 검증할 온톨로지"| MOL
  OAN -->|"레코드·원문 구절"| AOM
  AOM -->|"스키마·기존 키"| OAN
  PRE <-->|"단일 MCP 진입점"| AMC
  AMC <-->|"MCP 컨텍스트·메모리"| AOM
  PRE <-->|"작업 중 브랜치 제어"| GOA
  AOM -->|"의사결정 온톨로지"| GOA
  FPS -.->|"분류된 시각 데이터"| OAN
  AOM -->|"구조화된 개념"| DRW
  AOM -->|"구조화된 모티프와 테마"| CMP
  AMC -->|"시각 산출물 생성"| DRW
  AMC -->|"음악·오디오 합성"| CMP
  AMC -->|"작업 중 요청"| GOA
```

실선은 프로젝트 README에 적혀 있거나 실제로 실행해 확인한 연결이고, 점선은 직접 설정해서 쓰는 조합입니다.

<!-- universe:map:end -->

---

<a name="preconquer"></a>

## Preconquer: End to end workplace for AI Agents

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/icon.png" width="96" height="96" alt="Preconquer의 검은 투구">

[**Preconquer**](https://goyodrive.com/product/preconquer/)는 여러 AI 에이전트를 실행하고 미션마다 정한 완료 기준을 충족했는지 자동으로 확인하는 Yuniverse의 작업 공간입니다. 에이전트 관리, 브라우저와 데스크톱 앱 조작, 메신저, 메일, 노트, 이슈 추적, CRM, 봇, 워크플로우를 한곳에서 쓸 수 있습니다. macOS, Windows, Linux를 지원합니다. [제품 페이지](https://goyodrive.com/product/preconquer/)와 [Preconquer GitHub 프로필](https://github.com/preconquer)에서 자세히 볼 수 있습니다.

---

## 온톨로지 트릴로지 (The Ontology Trilogy)

세 개의 공개 프로젝트가 한 집단의 원본 데이터를 AI 어시스턴트가 조회하고 출처까지 인용할 수 있는 지식으로 바꿉니다. 각각 따로 쓸 수 있고, 서로가 만든 결과를 그대로 읽기 때문에 함께 쓰면 하나의 순환으로 돌아갑니다.

<!-- universe:trilogy:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  I["I · ontology-anything<br/>관계 추출"] -->|"property_graph"| II["II · meta-ontology-lean<br/>Lean 4로 매핑 검증"]
  II -->|"검증한 매핑과 진단 결과"| III["III · auto-ontology-mcp<br/>용어 매핑 적용"]
  III -->|"다시 검증할 온톨로지"| II
  I -->|"레코드·개념·원문 구절"| III
  III -->|"스키마·기존 키"| I
```

| | 프로젝트 | 하는 일 | 넘겨주는 것 |
|:-:|---|---|---|
| I | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | 폴더를 병합하지 않고 추출하면 파일별 출처를 보존합니다. | II에 `property_graph`, III에 레코드와 파티션 키 |
| II | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Meta Ontology Lean GitHub Action은 온톨로지 버전을 비교하고 호환성을 깨는 변경을 풀 리퀘스트에 표시합니다. | III에 검증한 매핑과 진단 결과, I에 수정한 스키마 |
| III | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | 값이 적용되는 날짜와 출처의 기록 시점을 지정하면 당시 알려진 값과 그 근거를 돌려줍니다. | I에 스키마와 기존 키, II에 다시 검증할 온톨로지 |

<!-- universe:trilogy:end -->

---

## 하려는 일로 도구 고르기

하려는 일을 찾아 시작 명령을 붙여 넣거나 링크를 여세요. 명령은 모두 빈 홈 폴더에서 실행해 보고 실었으며, AI 클라이언트 설정을 바꾸는 명령은 그 부분만 빼고 실행했습니다. AI 에이전트는 같은 목록을 [`llms.txt`](llms.txt)에서 읽을 수 있습니다.

<!-- universe:tasks:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| 하려는 일 | 프로젝트 | 시작 |
| --- | --- | --- |
| 여러 AI 에이전트에게 한곳에서 일 맡기기 | [**preconquer**](https://goyodrive.com/product/preconquer/) | [제품 페이지](https://goyodrive.com/product/preconquer/) |
| 모든 AI 클라이언트의 MCP 서버를 허브 하나로 모으기 | [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | `npx meta-agentic-mcp init` |
| 파일을 온톨로지로 바꾸기 | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | `cargo install --git https://github.com/gogoymh/ontology-anything ontology-anything` |
| 서로 다른 온톨로지 사이의 매핑 검증하기 | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | `lake exe meta-ontology check demo`<br>(클론한 레포 안에서 실행) |
| 내 지식을 AI 어시스턴트가 조회하고 인용하게 하기 | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`<br>(Claude Code 기준, 다른 클라이언트는 README 참고) |
| 에이전트가 일하는 도중에 요청을 바꾸거나 더하기 | [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install` |
| 에이전트에게 캔버스와 브러시 주기 | [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | `git clone https://github.com/gogoymh/drawing-mcp.git`<br>(이어서 README의 Quick start를 따라 진행) |
| 에이전트에게 작곡과 믹싱 맡기기 | [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | `git clone https://github.com/gogoymh/composing-mcp.git`<br>(이어서 README의 Quick start를 따라 진행) |
| iPhone 사진을 몇 장만 직접 분류하고 나머지는 AI에 맡기기 | [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | [App Store](https://apps.apple.com/app/fewshot-ai-photo-sorter/id6824167683) |

<!-- universe:tasks:end -->

---

## 허브 하나로 도구 연결하기

그림, 작곡, 지식 베이스, GOA 도구를 `meta-agentic-mcp` 허브 하나에 연결하면 에이전트가 함께 쓸 수 있습니다. 아래 연결은 모두 실제로 만들어 허브를 거쳐 도구를 호출해 봤습니다.

<!-- universe:recipes:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

<details>
<summary><code>drawing</code>, <code>composing</code>, <code>knowledge</code>, <code>goa</code> 연결 명령</summary>

먼저 `npx meta-agentic-mcp init`을 한 번 실행하고, 쓰려는 도구를 각 README의 Quick start대로 준비한 다음 허브에 추가하세요. `/path/to`는 레포를 클론한 폴더로 바꿔 주세요.

```bash
npx meta-agentic-mcp add drawing --command node --args "/path/to/drawing-mcp/src/server.js"
npx meta-agentic-mcp add composing --command uv --args "--directory,/path/to/composing-mcp,run,composing-mcp"
npx meta-agentic-mcp add knowledge --command uvx --args "--from,git+https://github.com/gogoymh/auto-ontology-mcp,auto-ontology-mcp"
npx meta-agentic-mcp add goa --command ~/.local/bin/goa --args "mcp,--repo,/path/to/goa-conversation,--llm,offline,--decision,local"
```

이제 에이전트에게 이렇게 부탁해 보세요. "내 MCP 허브의 drawing 서버로 {고양이} 그림을 그려서 PNG로 저장해 줘."

</details>

<!-- universe:recipes:end -->

---

<!-- universe:count:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

## 4개 영역(성좌)과 11개 서비스

<!-- universe:count:end -->

> 공개 저장소는 GitHub로, 소스가 비공개인 서비스는 웹사이트나 App Store로 연결됩니다.

<!-- universe:catalog:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| 영역 (Constellation) | 서비스 | 역할 | 바로가기 |
| --- | --- | --- | --- |
| **Command & Hub** | [**preconquer**](https://goyodrive.com/product/preconquer/) | AI 에이전트를 위한 엔드투엔드 워크플레이스 ([GitHub 프로필](https://github.com/preconquer)) | [Website ↗](https://goyodrive.com/product/preconquer/) |
| **Command & Hub** | [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | 여러 MCP 서버에 요청을 보내고, 서로 독립적인 조회를 동시에 실행하며, 오래 걸리는 호출은 작업 ID로 진행 상황을 확인할 수 있습니다. | [Public Repo ↗](https://github.com/gogoymh/meta-agentic-mcp) |
| **Ontology & Agent Core** | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | 직접 만든 스키마나 ohi.dev 카탈로그에서 이름으로 고른 스키마에 맞춰 파일에서 사실을 추출합니다. 표는 모델 없이 읽고, Ollama 같은 로컬 모델로도 돌아가며, 사실마다 출처를 보존합니다. | [Public Repo ↗](https://github.com/gogoymh/ontology-anything) |
| **Ontology & Agent Core** | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | 온톨로지 매핑을 이전 검사와 비교하고, 문제의 원인으로 지목한 규칙이 모두 필요한지 Lean 커널에서 증명합니다. | [Public Repo ↗](https://github.com/gogoymh/meta-ontology-lean) |
| **Ontology & Agent Core** | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | MCP로 지식 베이스를 조회할 때 SQL 필터가 ‘미완료 수리’ 같은 조건을 빠뜨리거나 반대로 적용하면 알려 줍니다. | [Public Repo ↗](https://github.com/gogoymh/auto-ontology-mcp) |
| **Ontology & Agent Core** | [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | 작업 중인 에이전트에 새 요청을 Git 브랜치로 보낼 수 있고, 모델을 연결하면 Git이 없는 폴더에서도 내 변경을 유지하며 에이전트의 파일 수정을 미리 보거나 적용하거나 되돌릴 수 있습니다. | [Public Repo ↗](https://github.com/gogoymh/git-ontology-agent) |
| **Creative & Visual** | [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | 레이어, 브러시, 대칭, SVG 내보내기, 애니메이션을 지원하는 AI 에이전트용 MCP 페인트 스튜디오 | [Public Repo ↗](https://github.com/gogoymh/drawing-mcp) |
| **Creative & Visual** | [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | 멀티트랙 작곡, 신시시스, DSP 믹싱, 하이브리드 청음 오디오 분석을 지원하는 자체 완결형 MCP 서버 ([샘플 듣기](https://gogoymh.github.io/composing-mcp/)) | [Public Repo ↗](https://github.com/gogoymh/composing-mcp) |
| **Creative & Visual** | [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | 퓨샷(Few-shot) AI 기반으로 사진과 시각 자료를 자동 분류하는 도구 | [Public Repo ↗](https://github.com/gogoymh/fewshot-ai-photo-sorter) · [App Store ↗](https://apps.apple.com/app/fewshot-ai-photo-sorter/id6824167683) |
| **Language & Scholar** | [**sentence-monster**](https://www.sentencemonster.com/) | 문장 표현과 언어 학습을 돕는 서비스 | [Website ↗](https://www.sentencemonster.com/) · [App Store ↗](https://apps.apple.com/app/sentence-monster/id6769966713) |
| **Language & Scholar** | [**scholar-monster**](https://scholarmonster.com/) | LaTeX 논문을 함께 쓰고, MCP로 AI 도구를 연결해 AI가 제안한 수정을 검토하는 서비스 | [Website ↗](https://scholarmonster.com/) |

<!-- universe:catalog:end -->

---

## 지금 실행할 수 있는 일

<!-- universe:jobs:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

줄마다 적힌 에이전트(Claude Code (claude-sonnet-5-6), Codex (gpt-6.2-sol))가 `meta-agentic-mcp`를 거쳐 그 부탁을 두 번 이상 연달아 해냈고, 그중 한 번 이상은 한국어로 부탁했습니다. 결과는 스크립트로 확인했습니다. {중괄호} 안의 말은 원하는 내용으로 바꿔 쓰세요.

| 에이전트에게 부탁할 말 | 쓰는 도구 | 해낸 에이전트 | 마지막 실행일 |
| --- | --- | --- | --- |
| 내 MCP 허브의 drawing 서버로 {고양이} 그림을 그려서 PNG로 저장해 줘. | drawing-mcp | Claude Code, Codex | 2026-12-26 |
| 내 MCP 허브의 drawing 서버로 {아침빵이라는 빵집}의 정사각형 로고를 만들어 줘. 이름은 따로 레이어에 넣고, 이름이 텍스트로 남는 벡터 SVG로 저장한 다음 그 파일은 고치지 마. | drawing-mcp | Claude Code, Codex | 2026-12-26 |
| 내 MCP 허브의 drawing 서버로 {로켓이 날아오르는 모습}을 네 프레임 이상의 애니메이션으로 만들어 GIF로 저장해 줘. | drawing-mcp | Claude Code, Codex | 2026-12-26 |
| 내 MCP 허브의 drawing 서버로 {민아}에게 줄 생일 카드를 만들어 줘. 촛불을 켠 케이크를 그리고 생일 축하 문구는 따로 레이어에 넣어서, 글자가 텍스트로 남는 벡터 SVG로 저장한 다음 그 파일은 고치지 마. | drawing-mcp | Claude Code, Codex | 2026-12-26 |
| 내 MCP 허브의 composing 서버로 악기를 두 개 이상 써서 짧은 {재즈} 곡을 만들고 WAV와 MIDI로 저장해 줘. | composing-mcp | Claude Code, Codex | 2026-12-25 |
| 내 MCP 허브의 composing 서버로 {경쾌한} 벨소리를 8초 정도로 만들어 줘. 멜로디는 알아듣기 쉽게 하고 WAV와 MIDI로 저장해 줘. | composing-mcp | Claude Code, Codex | 2026-12-26 |
| 내 MCP 허브의 knowledge 서버에 sales.csv를 데이터 소스로 불러와서 이 질문에 답해 줘. {어느 달 매출이 얼마로 가장 컸어?} | auto-ontology-mcp | Claude Code | 2026-12-25 |
| 내 MCP 허브의 knowledge 서버로 members.csv와 visits.csv를 데이터 소스 하나로 불러와 합친 다음 이 질문에 답해 줘. {누가 모두 합쳐 몇 분으로 가장 오래 운동했어?} | auto-ontology-mcp | Claude Code, Codex | 2026-12-26 |
| 내 MCP 허브의 knowledge 서버에 출처를 team wiki로 해서 이 내용을 기억해 줘: {회의실 이름은 은하수다}. 그다음 다시 검색해서 출처와 함께 읽어 줘. | auto-ontology-mcp | Claude Code, Codex | 2026-12-25 |
| 내 MCP 허브의 knowledge 서버에 출처를 decision log로 해서 이 결정과 이유를 기록해 줘: {정기 회의는 화요일에 한다, 월요일에는 휴가가 많기 때문이다}. 그다음 다시 찾아서 무엇을 왜 정했는지 알려 줘. | auto-ontology-mcp | Claude Code, Codex | 2026-12-26 |

이음마다 따로 확인한 경로는 73개입니다. 경로 전체를 한 번에 실행한 것은 아니며, `python3 scripts/universe.py jobs`나 [llms.txt](llms.txt)에서 볼 수 있습니다.

에이전트가 같은 방식으로 해낸 부탁이 29개 더 있습니다. 할 일을 `python3 scripts/universe.py find 병합 미리`처럼 적으면 붙여 넣을 부탁 문장과 서비스, 도구 140개 중 맞는 것을 찾아 주고, 할 수 있는 것이 없으면 없다고 답합니다.

`python3 scripts/universe.py find --batch --json 'draw a cat' '레이어를 합치기'`로 오프라인에서 일괄 검색할 수 있습니다. 요청을 하나씩 따옴표로 감싸 1~20개를 입력하세요. 요청당 최대 500자이며 빈 요청과 줄바꿈, 제어 문자는 허용하지 않습니다. JSON 배열은 입력 순서와 중복을 보존합니다. 각 항목에는 `query`, `status`(`found` 또는 `no_match`), `results`가 들어 있습니다. 결과가 없는 요청이 있어도 종료 코드는 0입니다. 잘못된 입력은 표준 출력 없이 종료 코드 2를 반환합니다. 도구 항목의 `ask`는 `null`이고 요청 항목의 `ask`는 제안입니다. 근거는 이전 실행의 기록입니다. 검색은 로컬 기록만 읽으며 입력한 요청을 실행하거나 현재 HEAD에서 검증하지 않습니다.

<!-- universe:jobs:end -->

---

## 대표 연계 시나리오 (Connected Workflows)

<!-- universe:flows:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

실선은 프로젝트 README에 적혀 있거나 실제로 실행해 확인한 연결이고, 점선은 직접 설정해서 쓰는 조합입니다.

### 1. 리서치·언어 학습 → 온톨로지 축적

논문에서 얻은 인사이트와 학습한 문장 표현이 흩어지지 않고 재사용 가능한 개인 지식 그래프로 축적됩니다.

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  SCM["scholar-monster"]
  SNM["sentence-monster"]
  OAN["ontology-anything"]
  MOL["meta-ontology-lean"]
  AOM["auto-ontology-mcp"]
  SCM -.->|"학술 인사이트·인용"| AOM
  SNM -.->|"언어 표현·패턴"| OAN
  OAN -->|"property_graph"| MOL
  MOL -->|"검증한 매핑과 진단 결과"| AOM
```

- **수집:** `scholar-monster`에서 논문 인사이트와 인용을 정리하고 `sentence-monster`에서 언어 표현과 패턴을 학습합니다. 아직 실행으로 확인하지 않음
- **구조화:** `ontology-anything`으로 한 문장에서 두 용어를 잇는 표현을 찾아 스키마에 정의한 관계를 추출합니다.
- **검증:** `meta-ontology-lean`으로 매핑을 검증하고 두 데이터셋에서 같은 논문의 저자 목록을 비교합니다.
- **활용:** `auto-ontology-mcp`에서 서로 충돌하는 사실을 확인한 뒤 MCP 클라이언트로 저자를 조회합니다.

### 2. 허브 중심 에이전트 협업 & Git 온톨로지 제어

복잡한 작업도 하나의 워크스페이스에서 실행하고, 중간 방향 수정은 Git 브랜치와 온톨로지 규칙으로 안전하게 제어합니다.

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  PRE["preconquer"]
  AMC["meta-agentic-mcp"]
  AOM["auto-ontology-mcp"]
  GOA["git-ontology-agent"]
  PRE <-->|"단일 MCP 진입점"| AMC
  AMC <-->|"MCP 컨텍스트·메모리"| AOM
  AOM -->|"의사결정 온톨로지"| GOA
  PRE <-->|"작업 중 브랜치 제어"| GOA
  AMC -->|"작업 중 요청"| GOA
```

- **오케스트레이션:** `preconquer`에서 여러 에이전트 세션을 한눈에 관리합니다.
- **라우팅:** `meta-agentic-mcp`를 단일 진입점으로 삼아 4개 메타 툴, 무재시작 핫스왑, 시크릿 격리로 모든 하위 MCP를 연결합니다.
- **컨텍스트 주입:** `auto-ontology-mcp`에서 프로젝트와 개인 지식 컨텍스트를 공급합니다.
- **브랜치·병합 제어:** `git-ontology-agent`로 작업 중인 에이전트에 요청을 보내고 온톨로지로 다시 할 일과 병합할 결과를 정합니다. 모델을 연결하면 적용 전에 파일 변경 내용을 보거나 적용 후 어떤 파일이 왜 바뀌었는지 물을 수 있습니다. GOA는 적용하지 않았거나 취소한 수정도 보관하므로 나중에 다시 확인할 수 있습니다.

### 3. 시각 데이터 분류·지식 구조화 → 창작·시각화

분류된 사진 컬렉션과 구조화된 개념이 AI 기반 시각 창작의 재료로 이어집니다.

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  FPS["fewshot-ai-photo-sorter"]
  OAN["ontology-anything"]
  AOM["auto-ontology-mcp"]
  DRW["drawing-mcp"]
  CMP["composing-mcp"]
  AMC["meta-agentic-mcp"]
  FPS -.->|"분류된 시각 데이터"| OAN
  OAN -->|"레코드·원문 구절"| AOM
  AOM -->|"구조화된 개념"| DRW
  AMC <-->|"MCP 컨텍스트·메모리"| AOM
  AMC -->|"음악·오디오 합성"| CMP
```

- **분류:** `fewshot-ai-photo-sorter`로 레퍼런스 이미지와 사진을 자동 정리합니다. 아직 실행으로 확인하지 않음
- **연결:** `ontology-anything`으로 사진을 정리한 Obsidian 노트에서 개념을 추출할 때 볼트 경로를 보존하면 `auto-ontology-mcp`가 같은 노트를 두 번 색인하지 않습니다.
- **창작:** `drawing-mcp`를 통해 그 개념으로 일러스트, 레이어 아트워크, 다이어그램, SVG를 생성합니다.
- **작곡:** 같은 `meta-agentic-mcp` 허브에 붙인 `composing-mcp`로 멀티트랙 작곡, 합성, DSP 믹싱, 하이브리드 청음 오디오 분석을 수행합니다.

<!-- universe:flows:end -->

---

## 브랜드 배너와 아이콘

<p>
  <img src="assets/yuniverse-icon.svg" alt="Yuniverse 아이콘" width="72" align="left">
  행성 궤도 안에 놓인 Y자 별자리입니다. 따로 떨어진 프로젝트들이 하나의 세계관으로 이어진다는 뜻을 담았습니다.
  맨 위의 8비트 애니메이션 배너가 이 아이콘을 품고 있고, Yuniverse의 모든 프로젝트에 이 배너가 들어갑니다.
</p>
<br clear="left">

다른 프로젝트 README에 아래 코드를 붙이면 됩니다. 배너는 이 레포에서 바로 불러오므로, 배너를 고치면 모든 프로젝트에 자동으로 반영됩니다.

```html
<a href="https://github.com/gogoymh/yuniverse"><img src="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg" alt="Part of Yuniverse" width="100%"></a>
```

여러 레포에 한 번에 넣을 수도 있습니다. `README.md`와 `README.ko.md` 끝에 블록을 붙이고, 다시 실행하면 중복 없이 갱신합니다.

```bash
scripts/add-yuniverse-icon.sh ../drawing-mcp ../composing-mcp ../auto-ontology-mcp
```

| 자산 | 용도 |
| --- | --- |
| [`assets/yuniverse-banner.svg`](assets/yuniverse-banner.svg) | 아이콘이 들어간 8비트 애니메이션 배너 (1200 × 320), `scripts/build-banner.py`로 생성 |
| [`assets/yuniverse-icon.svg`](assets/yuniverse-icon.svg) | 앱 아이콘, 프로필 이미지, 소셜 미리보기 (512 × 512) |
| [`assets/yuniverse-badge.svg`](assets/yuniverse-badge.svg) | 작은 "Part of Yuniverse" 배지 |

---

## 창작자 (Creator)

**Minhyeong Yu** — AI Researcher, Builder & Founder of GoyoDrive

| 채널 | 링크 |
| --- | --- |
| **GitHub** | [github.com/gogoymh](https://github.com/gogoymh) |
| **Google Scholar** | [scholar.google.com/citations?user=JtqCb5kAAAAJ](https://scholar.google.com/citations?user=JtqCb5kAAAAJ&hl=en) |
| **LinkedIn** | [linkedin.com/in/gogoymh](https://www.linkedin.com/in/gogoymh/) |
| **GoyoDrive** | [goyodrive.com](https://goyodrive.com) |

프로젝트 정보와 프로젝트를 잇는 연계 시나리오는 모두 [`data/universe.json`](data/universe.json) 한 곳에 있고, `python3 scripts/universe.py build`가 두 허브 페이지, [gogoymh](https://github.com/gogoymh)([`profile/README.md`](profile/README.md))와 [preconquer](https://github.com/preconquer)([`profile/preconquer/README.md`](profile/preconquer/README.md))의 GitHub 프로필, `llms.txt`를 함께 고칩니다. 시작 명령이나 연결 명령을 바꾸면 `python3 scripts/universe.py try`가 실제로 실행해 보고(macOS에서는 샌드박스 안에서 실행해 자기 임시 폴더에만 쓸 수 있고, 툴체인을 뺀 홈 폴더와 클립보드, 키체인, 화면, 로컬 포트에는 닿지 못합니다. Linux에서는 `bwrap`으로 파일을 똑같이 격리하며 Ubuntu 24.04에서 확인했습니다. 다만 로컬 포트는 막지 못합니다. 그 밖의 환경에서는 `--unsafe`를 붙여야만 실행합니다), 통과하기 전에는 `check`가 프로필 게시를 막습니다. Preconquer 워크플로우가 매일 레포 변경을 반영하고, 매주 모든 명령을 다시 실행합니다.
