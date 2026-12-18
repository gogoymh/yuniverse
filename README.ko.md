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

---

## 세계관 지도 (Universe Map)

<!-- universe:map:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  subgraph HUB["Command & Hub"]
    PRE["preconquer<br/>(워크스페이스 허브 · 🔒 Private)"]
    AMC["meta-agentic-mcp<br/>(통합 MCP 허브 · Public)"]
  end

  subgraph ONT["Ontology & Agent Core"]
    subgraph TRI["Ontology Trilogy"]
      OAN["ontology-anything<br/>(I · 추출 · Public)"]
      MOL["meta-ontology-lean<br/>(II · Lean 4 검증 · Public)"]
      AOM["auto-ontology-mcp<br/>(III · MCP 제공 · Public)"]
    end
    GOA["git-ontology-agent<br/>(브랜치·병합 에이전트 · Public)"]
  end

  subgraph SCH["Language & Scholar"]
    SCM["scholar-monster<br/>(논문·학술 리서치 · 🔒 Private)"]
    SNM["sentence-monster<br/>(문장·언어 학습 · 🔒 Private)"]
  end

  subgraph CRE["Creative & Visual"]
    DRW["drawing-mcp<br/>(MCP 페인트 스튜디오 · Public)"]
    CMP["composing-mcp<br/>(MCP 작곡 스튜디오 · Public)"]
    FPS["fewshot-ai-photo-sorter<br/>(퓨샷 사진 분류 · Public)"]
  end

  SCM -.->|"학술 인사이트·인용"| AOM
  SNM -.->|"언어 표현·패턴"| OAN
  OAN -->|"property_graph"| MOL
  MOL -->|"검증된 매핑"| AOM
  OAN -->|"레코드·원문 구절"| AOM
  AOM -->|"스키마·기존 키"| OAN
  PRE <-->|"단일 MCP 진입점"| AMC
  AMC <-->|"MCP 컨텍스트·메모리"| AOM
  PRE <-->|"작업 중 브랜치 제어"| GOA
  AOM -.->|"의사결정 온톨로지"| GOA
  FPS -.->|"분류된 시각 데이터"| OAN
  AOM -->|"구조화된 개념"| DRW
  AMC -->|"시각 산출물 생성"| DRW
  AMC -->|"음악·오디오 합성"| CMP
  AMC -->|"작업 중 요청"| GOA
```

실선은 프로젝트 README에 적혀 있거나 실제로 실행해 확인한 연결이고, 점선은 직접 설정해서 쓰는 조합입니다.

<!-- universe:map:end -->

---

## Preconquer

**End to end workplace for AI Agents.**

[**Preconquer**](https://goyodrive.com/product/preconquer/)는 여러 AI 에이전트가 한 책상 위에서 함께 일하는 Yuniverse의 Command & Hub입니다. 에이전트 오케스트레이터, 브라우저 유즈, 컴퓨터 유즈, 메신저, 메일, 노트, 이슈 트래커, CRM을 한곳에 묶고 자동 채점 미션, 봇, 워크플로우로 작업을 끝까지 밀어줍니다. macOS, Windows, Linux에서 쓸 수 있으며 [제품 페이지](https://goyodrive.com/product/preconquer/)와 [Preconquer GitHub 프로필](https://github.com/preconquer)에서 확인할 수 있습니다.

---

## 온톨로지 트릴로지 (The Ontology Trilogy)

세 개의 공개 프로젝트가 한 집단의 원본 데이터를 AI 어시스턴트가 조회하고 출처까지 인용할 수 있는 지식으로 바꿉니다. 각각 따로 쓸 수 있고, 서로가 만든 결과를 그대로 읽기 때문에 함께 쓰면 하나의 순환으로 돌아갑니다.

<!-- universe:trilogy:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  I["I · ontology-anything<br/>추출"] -->|"property_graph"| II["II · meta-ontology-lean<br/>검증"]
  II -->|"검증된 매핑"| III["III · auto-ontology-mcp<br/>제공"]
  I -->|"레코드·개념·원문 구절"| III
  III -->|"스키마·기존 키"| I
```

| | 프로젝트 | 하는 일 | 넘겨주는 것 |
|:-:|---|---|---|
| I | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | 텍스트·PDF·Office·HWP·이미지·오디오·비디오 등 어떤 파일이든 사실마다 출처가 붙은 온톨로지로 바꾸고, 스키마는 OWL 온톨로지·SQL DDL·JSON Schema·GraphQL SDL에서 바로 읽음 | II에 `property_graph`, III에 레코드 |
| II | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | OWL/RDF·SHACL shape·SQL DDL·JSON Schema·GraphQL SDL로 된 온톨로지와 스키마를 읽어 그 사이의 매핑을 Lean 4로 판정하고, 데이터가 제약을 지키는지 검사하며 보류된 사실로 스키마를 검토. 증명된 매핑은 모두 Lean 커널이 검사한 정리이며, 위변조를 드러내는 인증서가 함께 붙고, 0.2.0 GitHub Action은 풀 리퀘스트에서 온톨로지 파일이 바뀌면 의미 차이를 댓글로 남김 | III에 검증된 매핑, I에 수정된 스키마 |
| III | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | 온톨로지와 사실을, 대체되거나 철회된 사실의 이력까지 함께 저장해 두고, AI 어시스턴트가 MCP로 검증된 SQL과 검색을 써서 조회하게 함. I의 추출 결과나 II의 검증된 매핑은 호출 한 번으로 불러오고, 저장해 둔 검사 쿼리를 깨뜨린 쓰기 묶음은 되돌리고, 사용자마다 역할이 허용한 도구만 쓰게 함 | I에 스키마와 기존 키 |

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

이제 에이전트에게 이렇게 부탁해 보세요. "knowledge에 Orbit이라는 개념을 저장하고 다시 검색한 다음, 그 이름을 drawing으로 그려서 SVG로 저장해 줘."

</details>

<!-- universe:recipes:end -->

---

<!-- universe:count:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

## 4개 영역(성좌)과 11개 서비스

<!-- universe:count:end -->

> 공개 저장소는 GitHub로 바로 연결되며, 비공개 서비스는 `🔒 Private`으로 표기합니다.

<!-- universe:catalog:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| 영역 (Constellation) | 서비스 | 역할 | 공개 상태 |
| --- | --- | --- | --- |
| **Command & Hub** | [**preconquer**](https://goyodrive.com/product/preconquer/) | AI 에이전트를 위한 엔드투엔드 워크플레이스 ([GitHub 프로필](https://github.com/preconquer)) | 🔒 Private |
| **Command & Hub** | [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | 4개 메타 툴과 무재시작 핫스왑을 갖춘 단일 진입점 통합 MCP 허브·라우터. 공식 MCP Registry에서 새 MCP 서버를 찾고, 여러 호출을 한 번에 묶어 실행하며, 승인은 에이전트가 아닌 사용자에게서만 받음. 라우터는 호스팅 API, Ollama 같은 로컬 모델, 로그인된 CLI 중 무엇으로든 돌아감 | [Public Repo ↗](https://github.com/gogoymh/meta-agentic-mcp) |
| **Ontology & Agent Core** | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | 텍스트·PDF·Office·HWP·이미지·오디오·비디오 등 어떤 데이터든 사실마다 출처(provenance)가 붙은 검증된 스키마 기반 온톨로지로 바꾸는 무상태 Rust CLI·HTTP/gRPC 엔진. 표와 중첩된 JSON·YAML·XML은 모델도 스키마도 없이 읽고, Ollama 같은 로컬 모델로 API 키 없이 돌리며, 플래그 하나로 추출 알고리즘과 출력 형식을 바꾸고, 폴더 전체를 온톨로지 하나로 합칠 수 있고, Meta Ontology Lean에서는 한쪽에 없던 도메인, 범위, 하위 속성, 함수성, 대칭을 더하는 속성 매핑이 같은 매핑으로 남지 않으며, 쌍이 있을 수 없는 관계는 반박됨 | [Public Repo ↗](https://github.com/gogoymh/ontology-anything) |
| **Ontology & Agent Core** | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | 여러 그룹이 OWL/RDF·SHACL shape·SQL DDL·JSON Schema·GraphQL SDL로 따로 만든 온톨로지를 서로 잇고, 어떤 매핑이 성립하는지 Lean 4가 판정하며, 데이터가 SHACL shape 등 제약을 지키는지 검사하고 보류된 사실로 스키마 오류도 검토. 논리와 데이터로 가릴 수 없는 것만 사람에게 남기고, 0.2.0 GitHub Action은 풀 리퀘스트에서 온톨로지 파일이 바뀌면 의미 차이를 댓글로 남김 | [Public Repo ↗](https://github.com/gogoymh/meta-ontology-lean) |
| **Ontology & Agent Core** | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | 시맨틱 레이어와 개인 지식 베이스를 Claude, ChatGPT 등 MCP 클라이언트에 MCP 서버로 제공하는 지식 코어. LLM API 키가 필요 없고, 데이터베이스와 CSV·JSON·Excel 파일, Obsidian 볼트까지 그대로 읽으며, 실행은 되지만 답이 틀리는 SQL을 경고하고, 답에 적힌 숫자가 조회 결과에 없으면 짚어 주고, 무언가 바뀌면 거기에 기대는 저장된 쿼리와 리포트만 다시 돌림 | [Public Repo ↗](https://github.com/gogoymh/auto-ontology-mcp) |
| **Ontology & Agent Core** | [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | 작업 중 대화를 Git 브랜치로 분리하고 온톨로지 기반으로 재작업·병합을 결정하는 에이전트 | [Public Repo ↗](https://github.com/gogoymh/git-ontology-agent) |
| **Creative & Visual** | [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | 레이어, 브러시, 대칭, SVG 내보내기, 애니메이션을 지원하는 AI 에이전트용 MCP 페인트 스튜디오 | [Public Repo ↗](https://github.com/gogoymh/drawing-mcp) |
| **Creative & Visual** | [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | 멀티트랙 작곡, 신시시스, DSP 믹싱, 하이브리드 청음 오디오 분석을 지원하는 자체 완결형 MCP 서버 ([샘플 듣기](https://gogoymh.github.io/composing-mcp/)) | [Public Repo ↗](https://github.com/gogoymh/composing-mcp) |
| **Creative & Visual** | [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | 퓨샷(Few-shot) AI 기반으로 사진과 시각 자료를 자동 분류하는 도구 | [Public Repo ↗](https://github.com/gogoymh/fewshot-ai-photo-sorter) |
| **Language & Scholar** | **sentence-monster** | 문장 표현과 언어 학습을 돕는 서비스 | 🔒 Private |
| **Language & Scholar** | **scholar-monster** | 논문 읽기, 학술 리서치 정리 및 학습을 돕는 서비스 | 🔒 Private |

<!-- universe:catalog:end -->

---

## 지금 실행할 수 있는 일

<!-- universe:jobs:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

- `auto-ontology-mcp -> meta-agentic-mcp -> git-ontology-agent -> preconquer`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/
- `auto-ontology-mcp -> meta-agentic-mcp -> preconquer -> git-ontology-agent`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; https://goyodrive.com/product/preconquer/; `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`
- `git-ontology-agent -> preconquer -> meta-agentic-mcp -> auto-ontology-mcp`: `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`; `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`
- `git-ontology-agent -> preconquer -> meta-agentic-mcp -> composing-mcp`: `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/composing-mcp.git`
- `git-ontology-agent -> preconquer -> meta-agentic-mcp -> drawing-mcp`: `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/drawing-mcp.git`
- `preconquer -> meta-agentic-mcp -> auto-ontology-mcp -> drawing-mcp`: https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`; `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `git clone https://github.com/gogoymh/drawing-mcp.git`
- `auto-ontology-mcp -> meta-agentic-mcp -> composing-mcp`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/composing-mcp.git`
- `auto-ontology-mcp -> meta-agentic-mcp -> drawing-mcp`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/drawing-mcp.git`
- `auto-ontology-mcp -> meta-agentic-mcp -> git-ontology-agent`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`
- `auto-ontology-mcp -> meta-agentic-mcp -> preconquer`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; https://goyodrive.com/product/preconquer/
- `git-ontology-agent -> preconquer -> meta-agentic-mcp`: `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`
- `meta-agentic-mcp -> auto-ontology-mcp -> drawing-mcp`: `npx meta-agentic-mcp init`; `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `git clone https://github.com/gogoymh/drawing-mcp.git`

나머지 28개 중 12개

### 예전 커밋에서 실행함

예전 커밋에서 실행한 경로가 24개입니다.

- `cargo install --git https://github.com/gogoymh/ontology-anything ontology-anything`: ontology-anything 실행 `f803890`, 헤드 `1cb553f`
- `lake exe meta-ontology check demo`: meta-ontology-lean 실행 `2c91de9`, 헤드 `ab5f861`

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
  MOL -->|"검증된 매핑"| AOM
```

- **수집:** `scholar-monster`에서 논문 인사이트와 인용을 정리하고 `sentence-monster`에서 언어 표현과 패턴을 학습합니다. 아직 실행으로 확인하지 않음
- **구조화:** `ontology-anything`으로 개념과 관계를 일관된 온톨로지 스키마로 정리합니다.
- **검증:** `meta-ontology-lean`으로 새 개념이 기존 온톨로지와 어떻게 이어지는지 검사해, 성립하는 매핑만 지식 베이스에 들어가게 합니다.
- **활용:** `auto-ontology-mcp`를 통해 어떤 MCP 클라이언트에서도 개인 지식 베이스를 바로 조회합니다.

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
  AOM -.->|"의사결정 온톨로지"| GOA
  PRE <-->|"작업 중 브랜치 제어"| GOA
  AMC -->|"작업 중 요청"| GOA
```

- **오케스트레이션:** `preconquer`에서 여러 에이전트 세션을 한눈에 관리합니다.
- **라우팅:** `meta-agentic-mcp`를 단일 진입점으로 삼아 4개 메타 툴, 무재시작 핫스왑, 시크릿 격리로 모든 하위 MCP를 연결합니다.
- **컨텍스트 주입:** `auto-ontology-mcp`에서 프로젝트와 개인 지식 컨텍스트를 공급합니다. 아직 실행으로 확인하지 않음
- **브랜치·병합 제어:** `git-ontology-agent`로 작업 중 요청을 브랜치 단위로 나누고 온톨로지 기준으로 병합합니다.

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
- **연결:** 분류된 시각 데이터를 `ontology-anything`으로 온톨로지 개념과 연결하고 `auto-ontology-mcp`에 보관합니다.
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

프로젝트 정보와 프로젝트를 잇는 연계 시나리오는 모두 [`data/universe.json`](data/universe.json) 한 곳에 있고, `python3 scripts/universe.py build`가 두 허브 페이지, [gogoymh](https://github.com/gogoymh)([`profile/README.md`](profile/README.md))와 [preconquer](https://github.com/preconquer)([`profile/preconquer/README.md`](profile/preconquer/README.md))의 GitHub 프로필, `llms.txt`를 함께 고칩니다. 시작 명령이나 연결 명령을 바꾸면 `python3 scripts/universe.py try`가 실제로 실행해 보고, 통과하기 전에는 `check`가 프로필 게시를 막습니다. Preconquer 워크플로우가 매일 레포 변경을 반영하고, 매주 모든 명령을 다시 실행합니다.
