# EONIA NEXUS · 이오니아 넥서스

**AI와 함께 인간의 인지와 창의성의 한계를 넘어서는 곳**

![별빛의 문 앞에서 새로운 지평을 바라보는 탐험가](site/art/horizon.webp)

우리는 한 사람이 머릿속에 그린 장면을 다른 사람이 직접 탐험할 수 있는 세계로 만듭니다. 인간이 질문을 고르고 AI와 함께 이미지와 코드로 옮깁니다. 결과를 직접 만져 보고, 예상과 어긋난 지점에서 다음 질문을 찾습니다.

[이오니아 넥서스](https://eonia.nexus/) · [GitHub 프로젝트 모음](https://github.com/teamprotofelix)

## 비전과 발전 계획

우리가 아직 질문해야 한다는 것조차 알지 못하는 것을 발견하려 합니다. AI와 함께 익숙한 전제를 검토하고, 낯선 현상을 직접 경험하며, 탐구 전후에 생각이 어떻게 달라졌는지 기록합니다.

[계획서 전문과 창립 선언문](VISION.md) · [웹에서 읽기](https://eonia.nexus/vision.html) · [6단계 로드맵](https://eonia.nexus/vision.html#roadmap)

## 네 가지 출발점

| 질문 | 직접 탐색하기 | 코드 |
| --- | --- | --- |
| 기억과 감각을 풍경으로 만들 수 있을까? | [NOEMA · Creative LAB](https://creative-lab.moip.ai.kr/)에서 예술과 인지, 생명과 우주를 잇는 38개 세계를 거닙니다. | [Creative_LAB](https://github.com/teamprotofelix/Creative_LAB) |
| 서로 다른 이야기들은 어디서 만날까? | [ASTRA](https://astra.moip.ai.kr/)에서 세계수의 가지를 따라 세계와 인물의 기억을 연결합니다. | [AstraHo](https://github.com/teamprotofelix/AstraHo) |
| 직관이 닿지 않는 우주를 어떻게 이해할까? | [AI Spacetime Lab](https://spacetime.moip.ai.kr/)에서 물리 시뮬레이션의 조건을 바꾸며 가설을 살핍니다. | [AI_Spacetime_Lab](https://github.com/teamprotofelix/AI_Spacetime_Lab) |
| 기계의 추론 과정을 직접 읽을 수 있을까? | [LOGOS-01](https://github.com/teamprotofelix/Logos_Symbolic_AI)에서 지식과 규칙을 브라우저에서 실행되는 코드로 검토합니다. | [Logos_Symbolic_AI](https://github.com/teamprotofelix/Logos_Symbolic_AI) |

## 다음 실험에 참여하기

예를 들어 ASTRA 속 행성 하나를 고르고 중력이 달라진다면 그곳의 건축과 생활이 어떻게 바뀔지 상상해 보세요. 물리 실험으로 확인할 부분과 이야기로 남길 부분을 나눠 [Issues](https://github.com/teamprotofelix/eonia_nexus/issues)에 제안해 주세요.

## 실행과 배포

- 저장소 루트에서 `python -m http.server 8000 --directory site` 실행 후 http://localhost:8000 접속
- 별도 패키지나 API 키 없이 정적 HTML, CSS, JavaScript와 WebP로 동작합니다.
- Settings → Pages에서 Source를 GitHub Actions로 지정합니다. main에 푸시하거나 Actions에서 수동 실행하면 site 폴더만 배포합니다.
- 운영 주소는 `eonia.nexus`입니다. 도메인 소유권을 확인한 후 Pages의 Custom domain과 DNS를 연결하고 HTTPS를 확인합니다. [GitHub 공식 설정 안내](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
