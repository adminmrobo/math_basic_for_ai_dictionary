**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 수리 도감 — 인공지능을 위한 수리적 기초

인공지능에 쓰이는 수학을 **열다섯 장, 125개 항목**으로 찾아보는 도감입니다. 연구소 수학 노트 인포그래픽 **MATH-01 ~ MATH-15** 전부를 바탕으로, 장마다 연구소 식구(박사·하루·초파리·주판봇·시아·모아·X1·X2·X3)가 돌아가며 안내합니다. 구성과 난이도는 자매편 [좌표 첫걸음](https://adminmrobo.github.io/hello_space_lab/index.html)을 본보기로, 고등학교 1학년 수학으로 출발할 수 있게 썼습니다.

- 사이트: https://adminmrobo.github.io/math_basic_for_ai_dictionary/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 기본 내용을 이야기로 먼저 보려면: [인공지능을 위한 수학 — 숫자로 담고, 한 번에 풀기](https://adminmrobo.github.io/math_for_ai_lab/) (목차에서 조교 하루가 추천)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 장마다 들어 있는 것
1. 안내 담당의 상황 질문과 「처음 오신 분께 — 3줄」
2. **도감 항목** — 원자료 슬라이드의 상자를 빠짐없이: 말로 먼저 · 숫자로 한 번 해 보기 · 학교 수학으로 보면 · AI에서는 · (접는) 식
3. **웃는 그림 2장** (16비트 픽셀풍, 지금은 임시 그림 — `docs/IMAGE_PROMPTS.md`)
4. **실험실** — 직접 움직이는 계산기·그래프 1개, 왜 이 방법 / 하루의 수식 상자, 박사의 정리
5. **AI 판단 코너** — 주판봇의 성급한 답에서 틀린 곳 찾기, 확인 퀴즈
6. **코랩 실습실** — ① 생성 AI 실습 프롬프트(복사) ② 실제 구현 코드(코랩에서 열기, .py/.ipynb) ③ 실행 결과 ④ 비교 과제
7. 정리 · 용어 카드 · 원자료와 다르게 쓴 곳 · 한계 · 지식 색인(#kg)·온톨로지 꾸러미(#export)

## 열다섯 장
| 원자료 | 파일 | 안내 | 제목 | 항목 | 웃는 그림 | 코랩 |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 박사 | 수학 기초 — 변수·식·함수 | 8 | 변수의 옷장, 상수의 고집 / 고장 난 자판기는 함수가 아니다 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 조교 하루 | 선형대수 기초 — 스칼라·벡터·행렬 | 9 | 전치당한 X2 / 단위행렬은 거울 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 조교 초파리 | 벡터 연산 — 더하기·내적·길이·각도 | 8 | 각도 90°의 냉전 / 길이 자랑 대회 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 조교 주판봇 | 행렬 연산 — 곱셈·전치·역행렬 | 8 | AB ≠ BA 소동 / 행렬식 0의 저주 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 시아 | 연립일차방정식 — Ax = b와 선형 회귀 | 7 | 평행선의 짝사랑 / 쌍둥이 방정식 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 확률 기초 — 사건·덧셈·곱셈 | 8 | 세 번 연속 홀수 사건 / 두 번 센 2번 눈 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 모아 | 조건부 확률과 베이즈 — 새 정보로 고치는 믿음 | 8 | 99% 검사의 배신 / 증거를 먹고 자라는 믿음 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 통계 기초 — 평균·분산·사분위 | 8 | 평균을 끌고 간 100점 / 평균은 같은데 반 분위기는 정반대 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 확률분포 — 이항·포아송·정규 | 9 | 콜센터의 포아송 예언 / 종 모양 줄서기 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 시아 | 상관과 공분산 — 함께 움직이는 정도 | 8 | 아이스크림과 상어 / r = 0의 함정 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 조교 주판봇 | 미적분 기초 — 극한·미분·적분 | 9 | h를 줄이는 다이어트 / 연쇄 법칙 기차 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 조교 하루 | 편미분과 그래디언트 — 여러 방향의 기울기 | 8 | 안개 속 하산 작전 / y는 잠깐 얼음! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 조교 초파리 | 최적화 — 경사하강과 학습률 | 8 | 학습률 1.1의 롤러코스터 / α = 0.0001의 달팽이 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 박사 | 고윳값·고유벡터와 PCA — 데이터의 주축 찾기 | 8 | 고집 센 화살표 / 납작해진 점 구름 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 총정리 — 공식 도감과 실전 예제 | 11 | X 삼총사의 공식 줄다리기 / ReLU 문지기 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | 하루(길 안내) | 목차 · 도감 검색 · 먼저 볼 곳 | 125 | — | — |
| — | `practice/index.html` | 넷 | 마지막 장 · 실전 연습장 (`#shop` `#clinic` `#train` `#compress`, 미션 12개) | — | — | — |

## 폴더
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

다시 만들기: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
검사: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 저작권
원자료는 연구소 수학 노트 인포그래픽(MATH-01~15)입니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 숫자 예시는 설명용이며 의료·경영·투자 판단의 근거가 아닙니다.

---

<a id="en"></a>

# Math Guide for AI — The mathematical foundations for artificial intelligence

A reference book for the math used in AI, with **fifteen chapters and 125 entries**. Built on the lab's math-notes infographics **MATH-01 to MATH-15** in full, each chapter is guided in turn by a lab member (Dr., Haru, Fruit Fly, AbaBot, Sia, Moa, X1, X2, X3). Its structure and difficulty follow the sister series [First Steps in Coordinates](https://adminmrobo.github.io/hello_space_lab/index.html), written so that Grade 10 school math is enough to start.

- Site: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- To see the basics as a story first: [Mathematics for AI — Pack Data into Numbers, Solve It in One Go](https://adminmrobo.github.io/math_for_ai_lab/) (Haru recommends it from the contents page)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in your browser.
- Auto switch: when you first visit a Korean page, if your browser language is supported, you are moved to that language's version. If you arrive at a translated address, it opens as is.
- Add `?lang=en` (or a similar code) to the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## What each chapter contains
1. The guide's situational question and a "For first-time visitors — 3 lines" section
2. **Reference entries** — every box from the original slides: plain words first · one try with numbers · school math · how AI uses it · (folded) formula
3. **Two smiling pictures** (16-bit pixel style; temporary art for now — `docs/IMAGE_PROMPTS.md`)
4. **Lab** — one calculator or graph you move, why this method / Haru's formula box, Dr.'s theorem
5. **AI Judgment Corner** — find the mistakes in AbaBot's hasty answers, and take a quiz to check.
6. **Colab practice room** — ① generative-AI practice prompt (copy) ② working implementation code (open in Colab, .py/.ipynb) ③ run result ④ comparison exercise
7. Summary · glossary cards · where we wrote it differently from the original · limits · knowledge index (#kg) and ontology export (#export)

## Fifteen chapters
| Original | Files | Guide | Title | Entries | Smiling pictures | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doctor | Math basics — variables, expressions, functions | 8 | Variables in a wardrobe, constants with stubborn habits / A broken vending machine is not a function | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Assistant Haru | Linear algebra basics — scalars, vectors, matrices | 9 | X2 transposed / The identity matrix is a mirror | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruit Fly Researcher | Vector operations — addition, dot product, length, angle | 8 | The cold war at 90° / The length-bragging contest | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matrix operations — multiplication, transpose, inverse | 8 | The AB ≠ BA scandal / The curse of a zero determinant | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Linear systems — Ax = b and linear regression | 7 | A parallel line's one-sided love / Twin equations | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Probability basics — events, addition, multiplication | 8 | Three odd numbers in a row / Counting the 2 twice | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Conditional probability and Bayes — beliefs revised by new information | 8 | The betrayal of the 99% test / A belief that grows on evidence | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistics basics — mean, variance, quartiles | 8 | A 100 that dragged the average / Same average, opposite class mood | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Probability distributions — binomial, Poisson, normal | 9 | The Poisson forecast of a call center / Lining up in a bell curve | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Correlation and covariance — how much things move together | 8 | Ice cream and sharks / The trap of r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Calculus basics — limits, derivatives, integrals | 9 | A diet that shrinks h / The chain-rule train | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Assistant Haru | Partial derivatives and gradients — slopes in many directions | 8 | The downhill plan in fog / y freezes for a moment! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruit Fly Researcher | Optimization — gradient descent and learning rate | 8 | The rollercoaster of learning rate 1.1 / The snail of α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doctor | Eigenvalues, eigenvectors and PCA — finding the principal axes of data | 8 | The stubborn arrow / A flattened point cloud | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Summary — formula reference and worked examples | 11 | The tug-of-war between the three X's formulas / The ReLU gatekeeper | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (route guide) | Contents · reference search · where to start | 125 | — | — |
| — | `practice/index.html` | Four | Final chapter · Practice room (`#shop` `#clinic` `#train` `#compress`, 12 missions) | — | — | — |

## Folders
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Rebuild: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Checks: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Copyright
The source material is the lab's math notebook infographics (MATH-01 to 15). The character names, settings, and artwork belong to the copyright holder, Ahn Sangsun, and may not be used without permission. The numeric examples are for illustration only and are not a basis for medical, business, or investment decisions.

---

<a id="zh"></a>

# 数学图鉴 — 人工智能的数学基础

这是一本可以按词查阅的图鉴，收录了人工智能用到的数学，共**十五章、125 个条目**。以研究所数学笔记信息图 **MATH-01 ~ MATH-15** 全部为基础，每章由研究所成员（博士·Haru·果蝇·算盘宝·西娅·茉雅·X1·X2·X3）轮流讲解。结构与难度以姊妹篇 [坐标入门](https://adminmrobo.github.io/hello_space_lab/index.html) 为范本，写成高中一年级数学即可开始的样子。

- 网站：https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html
- 文 · 安相善（(株)M-Robo 代表）· [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 想先用故事了解基础内容：[人工智能的数学 — 用数字装下，一次求解](https://adminmrobo.github.io/math_for_ai_lab/)（在目录中由助理 Haru 推荐）

## 语言

本系列有韩语原文和六个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，就会切换到该语言版本。若以译本地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 每章包含的内容
1. 讲解角色的情境提问与「给初次来访者的 — 三行」
2. **图鉴条目** — 原始幻灯片的方框一个不落：用话说 · 用数字试一次 · 用中学数学看 · 在 AI 里怎么用 · （可折叠的）公式
3. **两幅微笑画**（16 位像素风，目前为临时画作 — `docs/IMAGE_PROMPTS.md`）
4. **实验室** — 一个可亲手拨动的计算器·图表，为什么是这个方法 / Haru 的公式框，博士的定理
5. **AI 判断角** — 从算盘宝草率的答案中找出错误，确认小测验
6. **Colab 实习室** — ① 生成式 AI 实习提示词（可复制）② 实际实现代码（在 Colab 中打开，.py/.ipynb）③ 运行结果 ④ 对比作业
7. 总结 · 术语卡片 · 与原始资料不同之处 · 局限 · 知识索引（#kg）·本体论打包（#export）

## 十五章
| 原始资料 | 文件 | 导览 | 标题 | 条目 | 微笑画 | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 博士 | 数学基础 — 变量·式·函数 | 8 | 变量的衣柜，常数的固执 / 坏掉的自动售货机不是函数 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 助理 Haru | 线性代数基础 — 标量·向量·矩阵 | 9 | 被转置的 X2 / 单位矩阵是镜子 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 助理 果蝇 | 向量运算 — 加法·内积·长度·夹角 | 8 | 夹角 90° 的冷战 / 长度大赛 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 助理 算盘宝 | 矩阵运算 — 乘法·转置·逆矩阵 | 8 | AB ≠ BA 风波 / 行列式为 0 的诅咒 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 西娅 | 线性方程组 — Ax = b 与线性回归 | 7 | 平行线的单相思 / 双胞胎方程 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 概率基础 — 事件·加法·乘法 | 8 | 连续三次奇数的事件 / 数了两次的 2 点 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 茉雅 | 条件概率与贝叶斯 — 用新信息修正信念 | 8 | 99% 检验的背叛 / 靠证据成长的信念 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 统计基础 — 平均·方差·四分位 | 8 | 被 100 分拉高的平均 / 平均相同，班级气氛却截然相反 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 概率分布 — 二项·泊松·正态 | 9 | 呼叫中心的泊松预言 / 钟形排队 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 西娅 | 相关与协方差 — 一起变动的程度 | 8 | 冰淇淋与鲨鱼 / r = 0 的陷阱 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 助理 算盘宝 | 微积分基础 — 极限·导数·积分 | 9 | 缩小 h 的减肥法 / 链式法则火车 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 助理 Haru | 偏导数与梯度 — 多个方向的斜率 | 8 | 雾中下山行动 / y 暂时冻结！ | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 助理 果蝇 | 优化 — 梯度下降与学习率 | 8 | 学习率 1.1 的过山车 / α = 0.0001 的蜗牛 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 博士 | 特征值·特征向量与 PCA — 找出数据的主轴 | 8 | 固执的箭头 / 被压扁的点云 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 总复习 — 公式图鉴与实战示例 | 11 | X 三人组的公式拉锯 / ReLU 门卫 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru（导览） | 目录 · 图鉴检索 · 先看哪里 | 125 | — | — |
| — | `practice/index.html` | 四 | 最后一章 · 实战练习场（`#shop` `#clinic` `#train` `#compress`，共12个任务） | — | — | — |

## 文件夹
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

重新生成：`python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
检查：`python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 版权
原始资料为研究所数学笔记信息图（MATH-01~15）。角色名称、设定和插图未经版权所有者安尚善的许可不得使用。数字示例仅供说明，不作为医疗、经营或投资判断的依据。

---

<a id="ja"></a>

# 数理図鑑 — AIのための数理的基礎

Ein Lexikon, in dem man die Mathematik nachschlagen kann, die in der KI verwendet wird — **fünfzehn Kapitel, 125 Einträge**. Es beruht auf der gesamten Laborquellnotiz **MATH-01 bis MATH-15**, und in jedem Kapitel führt das Laborteam (Dr., Haru, Fruchtfliege, Abacus, Sia, Moa, X1, X2, X3) reihum. Aufbau und Schwierigkeitsgrad orientieren sich am Schwesterprojekt [Erster Schritt zu Koordinaten](https://adminmrobo.github.io/hello_space_lab/index.html) und sind so geschrieben, dass man mit Mathematik aus der ersten Klasse der Oberstufe beginnen kann.

- Website: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html
- Text · Ahn Sangsun (Geschäftsführer der M-Robo GmbH) · [Über die Autorin bzw. den Autor](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Wenn Sie die Grundlagen zuerst als Geschichte sehen möchten: [Mathematik für KI — Mit Zahlen festhalten, in einem Zug lösen](https://adminmrobo.github.io/math_for_ai_lab/) (im Inhalt von Assistentin Haru empfohlen)

## Sprache

Diese Reihe ist im koreanischen Original und in sechs Fremdsprachfassungen verfügbar.

- Auswahl: Im Sprachauswahlfeld oben im Menü oder im 🌐-Banner unten rechts wählen. Die gewählte Sprache wird im Browser gespeichert.
- Automatischer Wechsel: Wer die koreanische Seite zum ersten Mal aufruft und dessen Browsersprache unterstützt wird, wird in die Sprachfassung umgeleitet. Wer über eine Übersetzungsadresse kommt, bleibt dort.
- Mit `?lang=en` am Ende der Adresse öffnet sich die Seite direkt in dieser Sprache.
- Dateien der Sprachfassungen haben das Muster `Name.Sprachcode.html`.

<!-- i18n:langtable -->
| Sprache | Dateiname | Direkt ansehen |
|---|---|---|
| 한국어 | `index.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Was in jedem Kapitel steckt
1. Die Situationsfrage der führenden Figur und „Für Neulinge — 3 Zeilen“
2. **Lexikoneinträge** — alle Kästen der Quellfolien ohne Auslassung: zuerst mit Worten · einmal mit Zahlen durchrechnen · aus Sicht der Schulmathematik · in der KI · (einklappbare) Formel
3. **Zwei lächelnde Bilder** (16-Bit-Pixelstil, derzeit Platzhalterbilder — `docs/IMAGE_PROMPTS.md`)
4. **Experimentierlabor** — ein Rechner oder Diagramm zum direkten Bewegen, warum diese Methode / Harus Formelkasten, Dr.s Lehrsatz
5. **KI-Urteilsecke** — Fehlerfindung in den voreiligen Antworten von Abacus, Kontrollquiz
6. **Colab-Übungsraum** — ① Übungs-Prompt für generative KI (zum Kopieren) ② tatsächlich lauffähiger Code (in Colab öffnen, .py/.ipynb) ③ Ausgabe ④ Vergleichsauftrag
7. Zusammenfassung · Begriffskarten · Abweichungen von der Quelle · Grenzen · Wissensindex (#kg) · Ontologie-Paket (#export)

## Fünfzehn Kapitel
| Quelle | ファイル | Führung | Titel | Einträge | Lächelnde Bilder | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Dr. | Grundlagen der Mathematik — Variablen, Terme, Funktionen | 8 | Der Kleiderschrank der Variablen, der Eigensinn der Konstanten / Ein kaputter Automat ist keine Funktion | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Haru | Grundlagen der linearen Algebra — Skalare, Vektoren, Matrizen | 9 | Das transponierte X2 / Die Einheitsmatrix ist ein Spiegel | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruchtfliege | Vektoroperationen — Addition, inneres Produkt, Länge, Winkel | 8 | Der Kälte-Krieg bei 90° / Der Wettbewerb um die Länge | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Abacus | Matrixoperationen — Multiplikation, Transposition, Inverse | 8 | Das AB ≠ BA-Durcheinander / Der Fluch der Determinante 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Lineare Gleichungssysteme — Ax = b und lineare Regression | 7 | Die einseitige Liebe der Parallelen / Zwillingsgleichungen | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Grundlagen der Wahrscheinlichkeit — Ereignisse, Addition, Multiplikation | 8 | Dreimal hintereinander ungerade / Die zweimal gezählte 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Bedingte Wahrscheinlichkeit und Bayes — Überzeugungen, die sich mit neuer Information ändern | 8 | Der Verrat des 99-%-Tests / Eine Überzeugung, die von Belegen lebt | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Grundlagen der Statistik — Mittelwert, Varianz, Quartile | 8 | Die 100 Punkte, die den Schnitt verzerren / Gleicher Schnitt, gegensätzliche Stimmung in der Klasse | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Wahrscheinlichkeitsverteilungen — Binomial, Poisson, Normal | 9 | Die Poisson-Prophezeiung des Callcenters / Die glockenförmige Warteschlange | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Korrelation und Kovarianz — wie stark Größen gemeinsam schwanken | 8 | Eiscreme und Haie / Die Falle von r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Abacus | Grundlagen der Analysis — Grenzwert, Ableitung, Integral | 9 | Diät mit kleiner werdendem h / Die Kettenregel als Zug | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Haru | Partielle Ableitungen und Gradient — Steigungen in mehreren Richtungen | 8 | Der Abstieg im Nebel / y friert kurz ein! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruchtfliege | Optimierung — Gradientenabstieg und Lernrate | 8 | Die Achterbahn bei Lernrate 1,1 / Die Schnecke bei α = 0,0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Dr. | Eigenwerte, Eigenvektoren und PCA — die Hauptachsen der Daten finden | 8 | Der eigensinnige Pfeil / Die plattgedrückte Punktwolke | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Gesamtübersicht — Formelreferenz und praktische Beispiele | 11 | Das Seilziehen der X-Trio-Formeln / Der ReLU-Türsteher | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (Wegweiser) | Inhalt · Lexikonsuche · Zuerst hier lesen | 125 | — | — |
| — | `practice/index.html` | Sechs | 最終章 · 実践練習場（`#shop` `#clinic` `#train` `#compress`、ミッション12個） | — | — | — |

## フォルダ
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

作り直し: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
検査: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 著作権
原資料は研究所の数学ノートのインフォグラフィック（MATH-01〜15）です。キャラクターの名前・設定・絵は著作権者のアン・サンソン（Ahn Sangsun）の許可なく使用できません。数値例は説明用であり、医療・経営・投資の判断の根拠ではありません。

---

<a id="uz"></a>

# Matematik lugʻat — Sun'iy intellekt uchun matematik asoslar

Sun'iy intellektda ishlatiladigan matematikani **oʻn besh bob, 125 ta modda**da qidirib koʻradigan lugʻat. Tadqiqot laboratoriyasining matematik daftar infografikasi **MATH-01 ~ MATH-15** toʻliq asos qilingan; har bobda tadqiqot xodimlari (Doktor, Haru, pashsha, AbaBot, Sena, Moa, X1, X2, X3) navbatma-navbat tushuntiradi. Tuzilishi va darajasi qoʻshni [Koordinatalar birinchi qadami](https://adminmrobo.github.io/hello_space_lab/index.html) seriyasidan namuna olingan, 9-sinf algebra bilan boshlash mumkin qilib yozilgan.

- Sayt: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Asosiy mazmunni avval hikoya shaklida koʻrish uchun: [Sun'iy intellekt uchun matematika — soʻzlar bilan jamlab, bir zarbda yechish](https://adminmrobo.github.io/math_for_ai_lab/) (mundarijada Yordamchi Haru tavsiya qiladi)

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nashrda koʻriladi.

- Tanlash: sahifa yuqori menyusidagi 🌐 til tanlash ro'yxati yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Hoziroq ko‘rish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Har bobda nimalar bor
1. Yoʻriqnoma xodimining vaziyat savoli va «Birinchi marta kelganlarga — 3 qator»
2. **Lugʻat moddalari** — asl slaydlardagi hech bir qutini tashlamasdan: avval soʻz bilan · sonda bir marta sinab koʻring · maktab matematikasi bilan · AIda · (yigʻiladigan) formula
3. **Kulgili rasm 2 ta** (16 bitli piksel uslubi, hozircha vaqtinchalik rasm — `docs/IMAGE_PROMPTS.md`)
4. **Tajriba stendi** — oʻzingiz harakatlantiradigan hisoblagich yoki grafik 1 ta, nega bu usul / Haruning formula qutisi, Doktorning teoremasi
5. **AI hukm burchagi** — AbaBotning shoshqaloq javobidagi xatoni topish, tekshiruv savollari
6. **Colab mashgʻulot xonasi** — ① generativ AI uchun mashq soʻrovi (nusxalash) ② amaldagi kod (Colabda ochish, .py/.ipynb) ③ bajarish natijasi ④ solishtirish vazifasi
7. Xulosa · tushunchalar kartochkasi · asl nusxadan farq · cheklov · bilimlar indeksi (#kg) · ontologiya toʻplami (#export)

## Oʻn besh bob
| Asl nusxa | Fayllar | Yoʻriqnoma | Sarlavha | Moddalar | Kulgili rasm | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doktor | Matematik asoslar — oʻzgaruvchi, ifoda, funksiya | 8 | Oʻzgaruvchilar javonchasi va doimiylarning qaysarligi / Buzilgan avtomat funksiya emas | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Yordamchi Haru | Chiziqli algebra asoslari — skalyar, vektor, matritsa | 9 | Transpozitsiya qilingan X2 / Birlik matritsa — ko'zgu | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Yordamchi pashsha | Vektor amallari — qoʻshish, ichki koʻpaytma, uzunlik, burchak | 8 | 90° burchakdagi sovuq urush / Uzunlik tanlovi | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matritsa amallari — koʻpaytma, transpozitsiya, teskari matritsa | 8 | AB ≠ BA janjali / Determinant 0 la'nati | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sena | Chiziqli tenglamalar sistemasi — Ax = b va chiziqli regressiya | 7 | Parallel chiziqlarning yashirin muhabbati / Egizak tenglamalar | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Ehtimollik asoslari — hodisa, qoʻshish, koʻpaytma | 8 | Uch marta ketma-ket toq hodisa / Ikki marta sanalgan 2-raqam | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Shartli ehtimollik va Bayes — yangi maʼlumot bilan tuzatiladigan ishonch | 8 | 99% tekshiruvning xiyonati / Dalil bilan oʻsadigan ishonch | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistika asoslari — oʻrtacha, dispersiya, kvartil | 8 | Oʻrtachani tortib ketgan 100 ball / Oʻrtacha bir xil, sinf ruhi aksincha | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Ehtimollik taqsimotlari — binomial, Puasson, normal | 9 | Call-markazning Puasson bashorati / Qoʻngʻiroq shaklidagi navbat | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sena | Korrelyatsiya va kovariatsiya — birgalikda oʻzgarish darajasi | 8 | Muz krem va akula / r = 0 tuzogʻi | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Differensial hisob asoslari — limit, hosila, integral | 9 | h ni kamaytirish diyeti / Zanjir qoidasi poyezdi | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Yordamchi Haru | Xususiy hosila va gradient — bir necha yoʻnalishdagi qiyalik | 8 | Tuman ichida pastga tushish / y bir zumga muz! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Yordamchi pashsha | Optimallashtirish — gradient tushishi va oʻrganish tezligi | 8 | Oʻrganish tezligi 1.1 bilan rollercoaster / α = 0.0001 salyangoz | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doktor | Xos qiymatlar, xos vektorlar va PCA — maʼlumotning asosiy oʻqini topish | 8 | Qaysar strelka / Yassilashgan nuqtalar buluti | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Umumiy takror — formulalar lugʻati va amaliy misollar | 11 | X uchligining formula tortishuvi / ReLU darvozabon | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (yoʻl boshlovchi) | Mundarija · lugʻatdan qidirish · avval qarash joylari | 125 | — | — |
| — | `practice/index.html` | toʻrt | Oxirgi bob · Amaliy mashq zali (`#shop` `#clinic` `#train` `#compress`, 12 ta topshiriq) | — | — | — |

## Papka
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Qayta yaratish: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Tekshiruv: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Mualliflik huquqi
Manba ma'lumotlari — tadqiqot laboratoriyasining matematik eslatma infografikasi (MATH-01~15). Personajlar nomi, sozlamalari va rasmlari huquq egasi Ahn Sangsun ruxsatisiz ishlatilishi mumkin emas. Raqamli misollar tushuntirish uchun berilgan va tibbiy, tijorat yoki investitsiya qarorlari uchun asos bo'lmaydi.

---

<a id="ru"></a>

# Каталог математики — математическая основа искусственного интеллекта

Справочник математики, которая используется в ИИ: **пятнадцать глав, 125 статей**. Основан на **MATH-01 ~ MATH-15** — всех инфографиках математического конспекта лаборатории. В каждой главе сотрудники (Доктор, Хару, Дрозофила, АбаБот, Сия, Моа, X1, X2, X3) ведут по очереди. Структура и уровень сложности взяты с сестринской серии [«Координаты: первый шаг»](https://adminmrobo.github.io/hello_space_lab/index.html), написано так, чтобы можно было начать с курса алгебры 9 класса.

- Сайт: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html
- Текст · Ан Сангсун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Чтобы сначала увидеть базу в виде истории: [Математика для ИИ — сохраняем числа и решаем за один раз](https://adminmrobo.github.io/math_for_ai_lab/) (в содержании рекомендует ассистент Хару)

## Язык

Эта серия доступна на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Что есть в каждой главе
1. Вопрос ведущего из ситуации и «Для тех, кто впервые — 3 строки»
2. **Статьи справочника** — все блоки исходного слайда без пропусков: сначала словами · один раз числами · школьная математика · ИИ · (свёрнутые) формулы
3. **Две смешные картинки** (пиксель-арт 16 бит; пока временные — `docs/IMAGE_PROMPTS.md`)
4. **Лаборатория** — калькулятор или график, который двигается; зачем этот метод / формула Хару; вывод Доктора
5. **Угол «Суждение ИИ»** — ищем ошибку в поспешном ответе АбаБота, квиз для проверки
6. **Комната Colab** — ① промпт для генеративного ИИ (копировать) ② реализованный код (открыть в Colab, .py/.ipynb) ③ результат запуска ④ задание на сравнение
7. Итоги · карточки терминов · где написано иначе, чем в исходнике · ограничения · указатель знаний (#kg) · пакет онтологии (#export)

## пятнадцать глав
| исходник | Файлы | ведущий | название | статьи | смешные картинки | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Доцент | Основы математики — переменные, выражения, функции | 8 | Шкаф переменных и упрямство констант / Сломанный автомат не функция | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Ассистент Хару | Основы линейной алгебры — скаляры, векторы, матрицы | 9 | X2, которую транспонировали / Единичная матрица — зеркало | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Исследователь-дрозофила | Векторные операции — сложение, скалярное произведение, длина, угол | 8 | Холодная война на угле 90° / Соревнование по длине | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | АбаБот | Матричные операции — умножение, транспонирование, обратная матрица | 8 | Скандал из-за AB ≠ BA / Проклятие нулевого определителя | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Сия | Системы линейных уравнений — Ax = b и линейная регрессия | 7 | Безнадёжная любовь параллельных прямых / Близнецы-уравнения | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Основы вероятности — события, сложение, умножение | 8 | Три нечётных подряд / Считали дважды — двойка | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Моа | Условная вероятность и Байес — убеждения, которые меняют новые сведения | 8 | Предательство теста 99% / Вера, которая растёт на доказательствах | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Основы статистики — среднее, дисперсия, квартили | 8 | Средний балл тянут 100 баллов / среднее одинаковое, а настроение в классе совершенно противоположное | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Распределения вероятностей — биномиальное, Пуассона, нормальное | 9 | Предсказание колл-центра по Пуассону / Очередь в колокольчатой форме | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Сия | Корреляция и ковариация — степень совместного движения | 8 | Мороженое и акулы / Ловушка r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | АбаБот | Основы анализа — предел, производная, интеграл | 9 | Диета с уменьшением h / Поезд цепного правила | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Ассистент Хару | Частные производные и градиент — наклоны по нескольким направлениям | 8 | Операция «спуск в тумане» / y на время замерзает! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Исследователь-дрозофила | Оптимизация — градиентный спуск и скорость обучения | 8 | Американские горки при скорости 1.1 / Улитка при α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Доцент | Собственные значения, собственные векторы и PCA — поиск главных осей данных | 8 | Упрямая стрелка / Сплющенное облако точек | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Итоги — справочник формул и практические примеры | 11 | Спор о формулах трёх X / Привратник ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Хару (путеводитель) | Содержание · поиск по справочнику · с чего начать | 125 | — | — |
| — | `practice/index.html` | шесть | Последняя глава · Практический полигон (`#shop` `#clinic` `#train` `#compress`, 12 миссий) | — | — | — |

## Папки
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Пересборка: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Проверка: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Авторское право
Исходные данные — инфографика математических заметок лаборатории (MATH-01~15). Имена персонажей, настройки и изображения не могут использоваться без разрешения правообладателя Ahn Sangsun. Числовые примеры приведены для пояснения и не являются основанием для медицинских, управленческих или инвестиционных решений.

---

<a id="vi"></a>

# Sổ tay toán — Nền tảng toán học cho trí tuệ nhân tạo

Đây là từ điển để tra cứu **mười lăm chương, 125 mục** toán học dùng trong trí tuệ nhân tạo. Dựa trên toàn bộ infographic sổ tay toán của phòng nghiên cứu **MATH-01 ~ MATH-15**, mỗi chương được các thành viên phòng nghiên cứu (tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·X1·X2·X3) thay nhau hướng dẫn. Cấu trúc và độ khó lấy [Bước đi đầu tiên với tọa độ](https://adminmrobo.github.io/hello_space_lab/index.html) làm mẫu, được viết để bắt đầu từ toán lớp 10.

- Trang: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html
- Văn bản · An Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Nếu muốn xem nội dung nền tảng dưới dạng câu chuyện trước: [Toán cho trí tuệ nhân tạo — gói dữ liệu, giải một lần](https://adminmrobo.github.io/math_for_ai_lab/) (trợ lý Haru đã giới thiệu trong mục lục)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì có trong mỗi chương
1. Câu hỏi tình huống của người hướng dẫn và "Gửi người mới — 3 dòng"
2. **Mục từ điển** — không bỏ sót hộp nào trong slide gốc: bằng lời trước · thử bằng số một lần · nhìn bằng toán phổ thông · trong AI · công thức (gấp lại)
3. **Hai tranh vui** (phong cách pixel 16-bit, hiện là tranh tạm — `docs/IMAGE_PROMPTS.md`)
4. **Phòng thí nghiệm** — một máy tính·đồ thị tương tác, tại sao phương pháp này / hộp công thức của Haru, định lý của tiến sĩ
5. **Góc phán đoán AI** — tìm chỗ sai trong câu trả lời vội vàng của AbaBot, quiz kiểm tra
6. **Phòng thực hành Colab** — ① prompt thực hành AI tạo sinh (sao chép) ② mã triển khai thực tế (mở trên Colab, .py/.ipynb) ③ kết quả chạy ④ bài tập so sánh
7. Tóm tắt · thẻ thuật ngữ · chỗ viết khác bản gốc · giới hạn · chỉ mục tri thức (#kg)·gói ontology (#export)

## Mười lăm chương
| Bản gốc | Tệp | Hướng dẫn | Tiêu đề | Mục | Tranh vui | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Tiến sĩ | Nền tảng toán — biến·biểu thức·hàm | 8 | Tủ quần áo của biến, sự cố chấp của hằng / Máy bán hàng hỏng không phải là hàm | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Trợ lý Haru | Nền tảng đại số tuyến tính — vô hướng·vector·ma trận | 9 | X2 bị chuyển vị / ma trận đơn vị là cái gương | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Trợ lý Ruồi giấm | Phép toán vector — cộng·tích vô hướng·độ dài·góc | 8 | Chiến tranh lạnh ở góc 90° / cuộc thi khoe độ dài | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Trợ lý AbaBot | Phép toán ma trận — nhân·chuyển vị·nghịch đảo | 8 | Vụ AB ≠ BA / lời nguyền định thức 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Hệ phương trình tuyến tính — Ax = b và hồi quy tuyến tính | 7 | Tình yêu đơn phương của hai đường song song / hai phương trình sinh đôi | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Nền tảng xác suất — biến cố·cộng·nhân | 8 | Biến cố lẻ ba lần liên tiếp / đếm hai lần mặt 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Xác suất có điều kiện và Bayes — niềm tin được sửa bởi thông tin mới | 8 | Phản bội của xét nghiệm 99% / niềm tin lớn lên nhờ bằng chứng | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Nền tảng thống kê — trung bình·phương sai·tứ phân vị | 8 | Điểm 100 kéo trung bình lên / trung bình bằng nhau mà không khí lớp hoàn toàn ngược | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Phân phối xác suất — nhị thức·Poisson·chuẩn | 9 | Dự báo Poisson của tổng đài / hàng xếp theo hình chuông | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Tương quan và hiệp phương sai — mức độ cùng biến thiên | 8 | Kem và cá mập / cái bẫy của r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Trợ lý AbaBot | Nền tảng vi tích phân — giới hạn·đạo hàm·tích phân | 9 | Ăn kiêng bằng cách giảm h / đoàn tàu quy tắc dây chuyền | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Trợ lý Haru | Đạo hàm riêng và gradient — độ dốc theo nhiều hướng | 8 | Chiến dịch xuống núi trong sương mù / y đóng băng tạm thời! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Trợ lý Ruồi giấm | Tối ưu — hạ gradient và tốc độ học | 8 | Tàu lượn của tốc độ học 1.1 / con sên của α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Tiến sĩ | Trị riêng·vector riêng và PCA — tìm trục chính của dữ liệu | 8 | Mũi tên cố chấp / đám mây điểm bị dẹt | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Tổng kết — bảng công thức và ví dụ thực hành | 11 | Cuộc giằng co công thức của bộ ba X / cửa ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (hướng dẫn) | Mục lục · tra cứu từ điển · nên xem trước | 125 | — | — |
| — | `practice/index.html` | Bốn | Trang cuối · Phòng luyện tập thực hành (`#shop` `#clinic` `#train` `#compress`, 12 nhiệm vụ) | — | — | — |

## Thư mục
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Dựng lại: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Kiểm tra: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Bản quyền
Dữ liệu gốc là infographic ghi chú toán của Viện nghiên cứu (MATH-01~15). Tên nhân vật, thiết lập và hình vẽ thuộc bản quyền của tác giả Ahn Sangsun, không được sử dụng khi chưa có sự cho phép. Các ví dụ số chỉ nhằm mục đích giải thích và không phải là căn cứ cho quyết định y tế, kinh doanh hay đầu tư.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Math Guide for AI — The mathematical foundations for artificial intelligence

A reference book for the math used in AI, with **fifteen chapters and 125 entries**. Built on the lab's math-notes infographics **MATH-01 to MATH-15** in full, each chapter is guided in turn by a lab member (Dr., Haru, Fruit Fly, AbaBot, Sia, Moa, X1, X2, X3). Its structure and difficulty follow the sister series [First Steps in Coordinates](https://adminmrobo.github.io/hello_space_lab/index.html), written so that Grade 10 school math is enough to start.

- Site: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- To see the basics as a story first: [Mathematics for AI — Pack Data into Numbers, Solve It in One Go](https://adminmrobo.github.io/math_for_ai_lab/) (Haru recommends it from the contents page)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in your browser.
- Auto switch: when you first visit a Korean page, if your browser language is supported, you are moved to that language's version. If you arrive at a translated address, it opens as is.
- Add `?lang=en` (or a similar code) to the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## What each chapter contains
1. The guide's situational question and a "For first-time visitors — 3 lines" section
2. **Reference entries** — every box from the original slides: plain words first · one try with numbers · school math · how AI uses it · (folded) formula
3. **Two smiling pictures** (16-bit pixel style; temporary art for now — `docs/IMAGE_PROMPTS.md`)
4. **Lab** — one calculator or graph you move, why this method / Haru's formula box, Dr.'s theorem
5. **AI Judgment Corner** — find the mistakes in AbaBot's hasty answers, and take a quiz to check.
6. **Colab practice room** — ① generative-AI practice prompt (copy) ② working implementation code (open in Colab, .py/.ipynb) ③ run result ④ comparison exercise
7. Summary · glossary cards · where we wrote it differently from the original · limits · knowledge index (#kg) and ontology export (#export)

## Fifteen chapters
| Original | Files | Guide | Title | Entries | Smiling pictures | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doctor | Math basics — variables, expressions, functions | 8 | Variables in a wardrobe, constants with stubborn habits / A broken vending machine is not a function | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Assistant Haru | Linear algebra basics — scalars, vectors, matrices | 9 | X2 transposed / The identity matrix is a mirror | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruit Fly Researcher | Vector operations — addition, dot product, length, angle | 8 | The cold war at 90° / The length-bragging contest | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matrix operations — multiplication, transpose, inverse | 8 | The AB ≠ BA scandal / The curse of a zero determinant | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Linear systems — Ax = b and linear regression | 7 | A parallel line's one-sided love / Twin equations | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Probability basics — events, addition, multiplication | 8 | Three odd numbers in a row / Counting the 2 twice | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Conditional probability and Bayes — beliefs revised by new information | 8 | The betrayal of the 99% test / A belief that grows on evidence | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistics basics — mean, variance, quartiles | 8 | A 100 that dragged the average / Same average, opposite class mood | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Probability distributions — binomial, Poisson, normal | 9 | The Poisson forecast of a call center / Lining up in a bell curve | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Correlation and covariance — how much things move together | 8 | Ice cream and sharks / The trap of r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Calculus basics — limits, derivatives, integrals | 9 | A diet that shrinks h / The chain-rule train | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Assistant Haru | Partial derivatives and gradients — slopes in many directions | 8 | The downhill plan in fog / y freezes for a moment! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruit Fly Researcher | Optimization — gradient descent and learning rate | 8 | The rollercoaster of learning rate 1.1 / The snail of α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doctor | Eigenvalues, eigenvectors and PCA — finding the principal axes of data | 8 | The stubborn arrow / A flattened point cloud | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Summary — formula reference and worked examples | 11 | The tug-of-war between the three X's formulas / The ReLU gatekeeper | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (route guide) | Contents · reference search · where to start | 125 | — | — |
| — | `practice/index.html` | Four | Final chapter · Practice room (`#shop` `#clinic` `#train` `#compress`, 12 missions) | — | — | — |

## Folders
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Rebuild: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Checks: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Copyright
The source material is the lab's math notebook infographics (MATH-01 to 15). The character names, settings, and artwork belong to the copyright holder, Ahn Sangsun, and may not be used without permission. The numeric examples are for illustration only and are not a basis for medical, business, or investment decisions.

---

<a id="en"></a>

# Math Guide for AI — The mathematical foundations for artificial intelligence

A reference book for the math used in AI, with **fifteen chapters and 125 entries**. Built on the lab's math-notes infographics **MATH-01 to MATH-15** in full, each chapter is guided in turn by a lab member (Dr., Haru, Fruit Fly, AbaBot, Sia, Moa, X1, X2, X3). Its structure and difficulty follow the sister series [First Steps in Coordinates](https://adminmrobo.github.io/hello_space_lab/index.html), written so that Grade 10 school math is enough to start.

- Site: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- To see the basics as a story first: [Mathematics for AI — Pack Data into Numbers, Solve It in One Go](https://adminmrobo.github.io/math_for_ai_lab/) (Haru recommends it from the contents page)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in your browser.
- Auto switch: when you first visit a Korean page, if your browser language is supported, you are moved to that language's version. If you arrive at a translated address, it opens as is.
- Add `?lang=en` (or a similar code) to the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## What each chapter contains
1. The guide's situational question and a "For first-time visitors — 3 lines" section
2. **Reference entries** — every box from the original slides: plain words first · one try with numbers · school math · how AI uses it · (folded) formula
3. **Two smiling pictures** (16-bit pixel style; temporary art for now — `docs/IMAGE_PROMPTS.md`)
4. **Lab** — one calculator or graph you move, why this method / Haru's formula box, Dr.'s theorem
5. **AI Judgment Corner** — find the mistakes in AbaBot's hasty answers, and take a quiz to check.
6. **Colab practice room** — ① generative-AI practice prompt (copy) ② working implementation code (open in Colab, .py/.ipynb) ③ run result ④ comparison exercise
7. Summary · glossary cards · where we wrote it differently from the original · limits · knowledge index (#kg) and ontology export (#export)

## Fifteen chapters
| Original | Files | Guide | Title | Entries | Smiling pictures | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doctor | Math basics — variables, expressions, functions | 8 | Variables in a wardrobe, constants with stubborn habits / A broken vending machine is not a function | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Assistant Haru | Linear algebra basics — scalars, vectors, matrices | 9 | X2 transposed / The identity matrix is a mirror | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruit Fly Researcher | Vector operations — addition, dot product, length, angle | 8 | The cold war at 90° / The length-bragging contest | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matrix operations — multiplication, transpose, inverse | 8 | The AB ≠ BA scandal / The curse of a zero determinant | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Linear systems — Ax = b and linear regression | 7 | A parallel line's one-sided love / Twin equations | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Probability basics — events, addition, multiplication | 8 | Three odd numbers in a row / Counting the 2 twice | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Conditional probability and Bayes — beliefs revised by new information | 8 | The betrayal of the 99% test / A belief that grows on evidence | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistics basics — mean, variance, quartiles | 8 | A 100 that dragged the average / Same average, opposite class mood | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Probability distributions — binomial, Poisson, normal | 9 | The Poisson forecast of a call center / Lining up in a bell curve | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Correlation and covariance — how much things move together | 8 | Ice cream and sharks / The trap of r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Calculus basics — limits, derivatives, integrals | 9 | A diet that shrinks h / The chain-rule train | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Assistant Haru | Partial derivatives and gradients — slopes in many directions | 8 | The downhill plan in fog / y freezes for a moment! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruit Fly Researcher | Optimization — gradient descent and learning rate | 8 | The rollercoaster of learning rate 1.1 / The snail of α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doctor | Eigenvalues, eigenvectors and PCA — finding the principal axes of data | 8 | The stubborn arrow / A flattened point cloud | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Summary — formula reference and worked examples | 11 | The tug-of-war between the three X's formulas / The ReLU gatekeeper | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (route guide) | Contents · reference search · where to start | 125 | — | — |
| — | `practice/index.html` | Four | Final chapter · Practice room (`#shop` `#clinic` `#train` `#compress`, 12 missions) | — | — | — |

## Folders
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Rebuild: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Checks: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Copyright
The source material is the lab's math notebook infographics (MATH-01 to 15). The character names, settings, and artwork belong to the copyright holder, Ahn Sangsun, and may not be used without permission. The numeric examples are for illustration only and are not a basis for medical, business, or investment decisions.

---

<a id="zh"></a>

# 数学图鉴 — 人工智能的数学基础

这是一本可以按词查阅的图鉴，收录了人工智能用到的数学，共**十五章、125 个条目**。以研究所数学笔记信息图 **MATH-01 ~ MATH-15** 全部为基础，每章由研究所成员（博士·Haru·果蝇·算盘宝·西娅·茉雅·X1·X2·X3）轮流讲解。结构与难度以姊妹篇 [坐标入门](https://adminmrobo.github.io/hello_space_lab/index.html) 为范本，写成高中一年级数学即可开始的样子。

- 网站：https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html
- 文 · 安相善（(株)M-Robo 代表）· [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 想先用故事了解基础内容：[人工智能的数学 — 用数字装下，一次求解](https://adminmrobo.github.io/math_for_ai_lab/)（在目录中由助理 Haru 推荐）

## 语言

本系列有韩语原文和六个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，就会切换到该语言版本。若以译本地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 每章包含的内容
1. 讲解角色的情境提问与「给初次来访者的 — 三行」
2. **图鉴条目** — 原始幻灯片的方框一个不落：用话说 · 用数字试一次 · 用中学数学看 · 在 AI 里怎么用 · （可折叠的）公式
3. **两幅微笑画**（16 位像素风，目前为临时画作 — `docs/IMAGE_PROMPTS.md`）
4. **实验室** — 一个可亲手拨动的计算器·图表，为什么是这个方法 / Haru 的公式框，博士的定理
5. **AI 判断角** — 从算盘宝草率的答案中找出错误，确认小测验
6. **Colab 实习室** — ① 生成式 AI 实习提示词（可复制）② 实际实现代码（在 Colab 中打开，.py/.ipynb）③ 运行结果 ④ 对比作业
7. 总结 · 术语卡片 · 与原始资料不同之处 · 局限 · 知识索引（#kg）·本体论打包（#export）

## 十五章
| 原始资料 | 文件 | 导览 | 标题 | 条目 | 微笑画 | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 博士 | 数学基础 — 变量·式·函数 | 8 | 变量的衣柜，常数的固执 / 坏掉的自动售货机不是函数 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 助理 Haru | 线性代数基础 — 标量·向量·矩阵 | 9 | 被转置的 X2 / 单位矩阵是镜子 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 助理 果蝇 | 向量运算 — 加法·内积·长度·夹角 | 8 | 夹角 90° 的冷战 / 长度大赛 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 助理 算盘宝 | 矩阵运算 — 乘法·转置·逆矩阵 | 8 | AB ≠ BA 风波 / 行列式为 0 的诅咒 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 西娅 | 线性方程组 — Ax = b 与线性回归 | 7 | 平行线的单相思 / 双胞胎方程 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 概率基础 — 事件·加法·乘法 | 8 | 连续三次奇数的事件 / 数了两次的 2 点 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 茉雅 | 条件概率与贝叶斯 — 用新信息修正信念 | 8 | 99% 检验的背叛 / 靠证据成长的信念 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 统计基础 — 平均·方差·四分位 | 8 | 被 100 分拉高的平均 / 平均相同，班级气氛却截然相反 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 概率分布 — 二项·泊松·正态 | 9 | 呼叫中心的泊松预言 / 钟形排队 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 西娅 | 相关与协方差 — 一起变动的程度 | 8 | 冰淇淋与鲨鱼 / r = 0 的陷阱 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 助理 算盘宝 | 微积分基础 — 极限·导数·积分 | 9 | 缩小 h 的减肥法 / 链式法则火车 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 助理 Haru | 偏导数与梯度 — 多个方向的斜率 | 8 | 雾中下山行动 / y 暂时冻结！ | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 助理 果蝇 | 优化 — 梯度下降与学习率 | 8 | 学习率 1.1 的过山车 / α = 0.0001 的蜗牛 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 博士 | 特征值·特征向量与 PCA — 找出数据的主轴 | 8 | 固执的箭头 / 被压扁的点云 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 总复习 — 公式图鉴与实战示例 | 11 | X 三人组的公式拉锯 / ReLU 门卫 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru（导览） | 目录 · 图鉴检索 · 先看哪里 | 125 | — | — |
| — | `practice/index.html` | 四 | 最后一章 · 实战练习场（`#shop` `#clinic` `#train` `#compress`，共12个任务） | — | — | — |

## 文件夹
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

重新生成：`python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
检查：`python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 版权
原始资料为研究所数学笔记信息图（MATH-01~15）。角色名称、设定和插图未经版权所有者安尚善的许可不得使用。数字示例仅供说明，不作为医疗、经营或投资判断的依据。

---

<a id="ja"></a>

# 数理図鑑 — AIのための数理的基礎

Ein Lexikon, in dem man die Mathematik nachschlagen kann, die in der KI verwendet wird — **fünfzehn Kapitel, 125 Einträge**. Es beruht auf der gesamten Laborquellnotiz **MATH-01 bis MATH-15**, und in jedem Kapitel führt das Laborteam (Dr., Haru, Fruchtfliege, Abacus, Sia, Moa, X1, X2, X3) reihum. Aufbau und Schwierigkeitsgrad orientieren sich am Schwesterprojekt [Erster Schritt zu Koordinaten](https://adminmrobo.github.io/hello_space_lab/index.html) und sind so geschrieben, dass man mit Mathematik aus der ersten Klasse der Oberstufe beginnen kann.

- Website: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html
- Text · Ahn Sangsun (Geschäftsführer der M-Robo GmbH) · [Über die Autorin bzw. den Autor](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Wenn Sie die Grundlagen zuerst als Geschichte sehen möchten: [Mathematik für KI — Mit Zahlen festhalten, in einem Zug lösen](https://adminmrobo.github.io/math_for_ai_lab/) (im Inhalt von Assistentin Haru empfohlen)

## Sprache

Diese Reihe ist im koreanischen Original und in sechs Fremdsprachfassungen verfügbar.

- Auswahl: Im Sprachauswahlfeld oben im Menü oder im 🌐-Banner unten rechts wählen. Die gewählte Sprache wird im Browser gespeichert.
- Automatischer Wechsel: Wer die koreanische Seite zum ersten Mal aufruft und dessen Browsersprache unterstützt wird, wird in die Sprachfassung umgeleitet. Wer über eine Übersetzungsadresse kommt, bleibt dort.
- Mit `?lang=en` am Ende der Adresse öffnet sich die Seite direkt in dieser Sprache.
- Dateien der Sprachfassungen haben das Muster `Name.Sprachcode.html`.

<!-- i18n:langtable -->
| Sprache | Dateiname | Direkt ansehen |
|---|---|---|
| 한국어 | `index.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Was in jedem Kapitel steckt
1. Die Situationsfrage der führenden Figur und „Für Neulinge — 3 Zeilen“
2. **Lexikoneinträge** — alle Kästen der Quellfolien ohne Auslassung: zuerst mit Worten · einmal mit Zahlen durchrechnen · aus Sicht der Schulmathematik · in der KI · (einklappbare) Formel
3. **Zwei lächelnde Bilder** (16-Bit-Pixelstil, derzeit Platzhalterbilder — `docs/IMAGE_PROMPTS.md`)
4. **Experimentierlabor** — ein Rechner oder Diagramm zum direkten Bewegen, warum diese Methode / Harus Formelkasten, Dr.s Lehrsatz
5. **KI-Urteilsecke** — Fehlerfindung in den voreiligen Antworten von Abacus, Kontrollquiz
6. **Colab-Übungsraum** — ① Übungs-Prompt für generative KI (zum Kopieren) ② tatsächlich lauffähiger Code (in Colab öffnen, .py/.ipynb) ③ Ausgabe ④ Vergleichsauftrag
7. Zusammenfassung · Begriffskarten · Abweichungen von der Quelle · Grenzen · Wissensindex (#kg) · Ontologie-Paket (#export)

## Fünfzehn Kapitel
| Quelle | ファイル | Führung | Titel | Einträge | Lächelnde Bilder | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Dr. | Grundlagen der Mathematik — Variablen, Terme, Funktionen | 8 | Der Kleiderschrank der Variablen, der Eigensinn der Konstanten / Ein kaputter Automat ist keine Funktion | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Haru | Grundlagen der linearen Algebra — Skalare, Vektoren, Matrizen | 9 | Das transponierte X2 / Die Einheitsmatrix ist ein Spiegel | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruchtfliege | Vektoroperationen — Addition, inneres Produkt, Länge, Winkel | 8 | Der Kälte-Krieg bei 90° / Der Wettbewerb um die Länge | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Abacus | Matrixoperationen — Multiplikation, Transposition, Inverse | 8 | Das AB ≠ BA-Durcheinander / Der Fluch der Determinante 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Lineare Gleichungssysteme — Ax = b und lineare Regression | 7 | Die einseitige Liebe der Parallelen / Zwillingsgleichungen | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Grundlagen der Wahrscheinlichkeit — Ereignisse, Addition, Multiplikation | 8 | Dreimal hintereinander ungerade / Die zweimal gezählte 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Bedingte Wahrscheinlichkeit und Bayes — Überzeugungen, die sich mit neuer Information ändern | 8 | Der Verrat des 99-%-Tests / Eine Überzeugung, die von Belegen lebt | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Grundlagen der Statistik — Mittelwert, Varianz, Quartile | 8 | Die 100 Punkte, die den Schnitt verzerren / Gleicher Schnitt, gegensätzliche Stimmung in der Klasse | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Wahrscheinlichkeitsverteilungen — Binomial, Poisson, Normal | 9 | Die Poisson-Prophezeiung des Callcenters / Die glockenförmige Warteschlange | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Korrelation und Kovarianz — wie stark Größen gemeinsam schwanken | 8 | Eiscreme und Haie / Die Falle von r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Abacus | Grundlagen der Analysis — Grenzwert, Ableitung, Integral | 9 | Diät mit kleiner werdendem h / Die Kettenregel als Zug | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Haru | Partielle Ableitungen und Gradient — Steigungen in mehreren Richtungen | 8 | Der Abstieg im Nebel / y friert kurz ein! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruchtfliege | Optimierung — Gradientenabstieg und Lernrate | 8 | Die Achterbahn bei Lernrate 1,1 / Die Schnecke bei α = 0,0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Dr. | Eigenwerte, Eigenvektoren und PCA — die Hauptachsen der Daten finden | 8 | Der eigensinnige Pfeil / Die plattgedrückte Punktwolke | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Gesamtübersicht — Formelreferenz und praktische Beispiele | 11 | Das Seilziehen der X-Trio-Formeln / Der ReLU-Türsteher | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (Wegweiser) | Inhalt · Lexikonsuche · Zuerst hier lesen | 125 | — | — |
| — | `practice/index.html` | Sechs | 最終章 · 実践練習場（`#shop` `#clinic` `#train` `#compress`、ミッション12個） | — | — | — |

## フォルダ
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

作り直し: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
検査: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 著作権
原資料は研究所の数学ノートのインフォグラフィック（MATH-01〜15）です。キャラクターの名前・設定・絵は著作権者のアン・サンソン（Ahn Sangsun）の許可なく使用できません。数値例は説明用であり、医療・経営・投資の判断の根拠ではありません。

---

<a id="uz"></a>

# Matematik lugʻat — Sun'iy intellekt uchun matematik asoslar

Sun'iy intellektda ishlatiladigan matematikani **oʻn besh bob, 125 ta modda**da qidirib koʻradigan lugʻat. Tadqiqot laboratoriyasining matematik daftar infografikasi **MATH-01 ~ MATH-15** toʻliq asos qilingan; har bobda tadqiqot xodimlari (Doktor, Haru, pashsha, AbaBot, Sena, Moa, X1, X2, X3) navbatma-navbat tushuntiradi. Tuzilishi va darajasi qoʻshni [Koordinatalar birinchi qadami](https://adminmrobo.github.io/hello_space_lab/index.html) seriyasidan namuna olingan, 9-sinf algebra bilan boshlash mumkin qilib yozilgan.

- Sayt: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Asosiy mazmunni avval hikoya shaklida koʻrish uchun: [Sun'iy intellekt uchun matematika — soʻzlar bilan jamlab, bir zarbda yechish](https://adminmrobo.github.io/math_for_ai_lab/) (mundarijada Yordamchi Haru tavsiya qiladi)

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nashrda koʻriladi.

- Tanlash: sahifa yuqori menyusidagi 🌐 til tanlash ro'yxati yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Hoziroq ko‘rish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Har bobda nimalar bor
1. Yoʻriqnoma xodimining vaziyat savoli va «Birinchi marta kelganlarga — 3 qator»
2. **Lugʻat moddalari** — asl slaydlardagi hech bir qutini tashlamasdan: avval soʻz bilan · sonda bir marta sinab koʻring · maktab matematikasi bilan · AIda · (yigʻiladigan) formula
3. **Kulgili rasm 2 ta** (16 bitli piksel uslubi, hozircha vaqtinchalik rasm — `docs/IMAGE_PROMPTS.md`)
4. **Tajriba stendi** — oʻzingiz harakatlantiradigan hisoblagich yoki grafik 1 ta, nega bu usul / Haruning formula qutisi, Doktorning teoremasi
5. **AI hukm burchagi** — AbaBotning shoshqaloq javobidagi xatoni topish, tekshiruv savollari
6. **Colab mashgʻulot xonasi** — ① generativ AI uchun mashq soʻrovi (nusxalash) ② amaldagi kod (Colabda ochish, .py/.ipynb) ③ bajarish natijasi ④ solishtirish vazifasi
7. Xulosa · tushunchalar kartochkasi · asl nusxadan farq · cheklov · bilimlar indeksi (#kg) · ontologiya toʻplami (#export)

## Oʻn besh bob
| Asl nusxa | Fayllar | Yoʻriqnoma | Sarlavha | Moddalar | Kulgili rasm | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doktor | Matematik asoslar — oʻzgaruvchi, ifoda, funksiya | 8 | Oʻzgaruvchilar javonchasi va doimiylarning qaysarligi / Buzilgan avtomat funksiya emas | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Yordamchi Haru | Chiziqli algebra asoslari — skalyar, vektor, matritsa | 9 | Transpozitsiya qilingan X2 / Birlik matritsa — ko'zgu | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Yordamchi pashsha | Vektor amallari — qoʻshish, ichki koʻpaytma, uzunlik, burchak | 8 | 90° burchakdagi sovuq urush / Uzunlik tanlovi | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matritsa amallari — koʻpaytma, transpozitsiya, teskari matritsa | 8 | AB ≠ BA janjali / Determinant 0 la'nati | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sena | Chiziqli tenglamalar sistemasi — Ax = b va chiziqli regressiya | 7 | Parallel chiziqlarning yashirin muhabbati / Egizak tenglamalar | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Ehtimollik asoslari — hodisa, qoʻshish, koʻpaytma | 8 | Uch marta ketma-ket toq hodisa / Ikki marta sanalgan 2-raqam | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Shartli ehtimollik va Bayes — yangi maʼlumot bilan tuzatiladigan ishonch | 8 | 99% tekshiruvning xiyonati / Dalil bilan oʻsadigan ishonch | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistika asoslari — oʻrtacha, dispersiya, kvartil | 8 | Oʻrtachani tortib ketgan 100 ball / Oʻrtacha bir xil, sinf ruhi aksincha | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Ehtimollik taqsimotlari — binomial, Puasson, normal | 9 | Call-markazning Puasson bashorati / Qoʻngʻiroq shaklidagi navbat | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sena | Korrelyatsiya va kovariatsiya — birgalikda oʻzgarish darajasi | 8 | Muz krem va akula / r = 0 tuzogʻi | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Differensial hisob asoslari — limit, hosila, integral | 9 | h ni kamaytirish diyeti / Zanjir qoidasi poyezdi | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Yordamchi Haru | Xususiy hosila va gradient — bir necha yoʻnalishdagi qiyalik | 8 | Tuman ichida pastga tushish / y bir zumga muz! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Yordamchi pashsha | Optimallashtirish — gradient tushishi va oʻrganish tezligi | 8 | Oʻrganish tezligi 1.1 bilan rollercoaster / α = 0.0001 salyangoz | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doktor | Xos qiymatlar, xos vektorlar va PCA — maʼlumotning asosiy oʻqini topish | 8 | Qaysar strelka / Yassilashgan nuqtalar buluti | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Umumiy takror — formulalar lugʻati va amaliy misollar | 11 | X uchligining formula tortishuvi / ReLU darvozabon | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (yoʻl boshlovchi) | Mundarija · lugʻatdan qidirish · avval qarash joylari | 125 | — | — |
| — | `practice/index.html` | toʻrt | Oxirgi bob · Amaliy mashq zali (`#shop` `#clinic` `#train` `#compress`, 12 ta topshiriq) | — | — | — |

## Papka
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Qayta yaratish: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Tekshiruv: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Mualliflik huquqi
Manba ma'lumotlari — tadqiqot laboratoriyasining matematik eslatma infografikasi (MATH-01~15). Personajlar nomi, sozlamalari va rasmlari huquq egasi Ahn Sangsun ruxsatisiz ishlatilishi mumkin emas. Raqamli misollar tushuntirish uchun berilgan va tibbiy, tijorat yoki investitsiya qarorlari uchun asos bo'lmaydi.

---

<a id="ru"></a>

# Каталог математики — математическая основа искусственного интеллекта

Справочник математики, которая используется в ИИ: **пятнадцать глав, 125 статей**. Основан на **MATH-01 ~ MATH-15** — всех инфографиках математического конспекта лаборатории. В каждой главе сотрудники (Доктор, Хару, Дрозофила, АбаБот, Сия, Моа, X1, X2, X3) ведут по очереди. Структура и уровень сложности взяты с сестринской серии [«Координаты: первый шаг»](https://adminmrobo.github.io/hello_space_lab/index.html), написано так, чтобы можно было начать с курса алгебры 9 класса.

- Сайт: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html
- Текст · Ан Сангсун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Чтобы сначала увидеть базу в виде истории: [Математика для ИИ — сохраняем числа и решаем за один раз](https://adminmrobo.github.io/math_for_ai_lab/) (в содержании рекомендует ассистент Хару)

## Язык

Эта серия доступна на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Что есть в каждой главе
1. Вопрос ведущего из ситуации и «Для тех, кто впервые — 3 строки»
2. **Статьи справочника** — все блоки исходного слайда без пропусков: сначала словами · один раз числами · школьная математика · ИИ · (свёрнутые) формулы
3. **Две смешные картинки** (пиксель-арт 16 бит; пока временные — `docs/IMAGE_PROMPTS.md`)
4. **Лаборатория** — калькулятор или график, который двигается; зачем этот метод / формула Хару; вывод Доктора
5. **Угол «Суждение ИИ»** — ищем ошибку в поспешном ответе АбаБота, квиз для проверки
6. **Комната Colab** — ① промпт для генеративного ИИ (копировать) ② реализованный код (открыть в Colab, .py/.ipynb) ③ результат запуска ④ задание на сравнение
7. Итоги · карточки терминов · где написано иначе, чем в исходнике · ограничения · указатель знаний (#kg) · пакет онтологии (#export)

## пятнадцать глав
| исходник | Файлы | ведущий | название | статьи | смешные картинки | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Доцент | Основы математики — переменные, выражения, функции | 8 | Шкаф переменных и упрямство констант / Сломанный автомат не функция | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Ассистент Хару | Основы линейной алгебры — скаляры, векторы, матрицы | 9 | X2, которую транспонировали / Единичная матрица — зеркало | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Исследователь-дрозофила | Векторные операции — сложение, скалярное произведение, длина, угол | 8 | Холодная война на угле 90° / Соревнование по длине | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | АбаБот | Матричные операции — умножение, транспонирование, обратная матрица | 8 | Скандал из-за AB ≠ BA / Проклятие нулевого определителя | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Сия | Системы линейных уравнений — Ax = b и линейная регрессия | 7 | Безнадёжная любовь параллельных прямых / Близнецы-уравнения | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Основы вероятности — события, сложение, умножение | 8 | Три нечётных подряд / Считали дважды — двойка | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Моа | Условная вероятность и Байес — убеждения, которые меняют новые сведения | 8 | Предательство теста 99% / Вера, которая растёт на доказательствах | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Основы статистики — среднее, дисперсия, квартили | 8 | Средний балл тянут 100 баллов / среднее одинаковое, а настроение в классе совершенно противоположное | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Распределения вероятностей — биномиальное, Пуассона, нормальное | 9 | Предсказание колл-центра по Пуассону / Очередь в колокольчатой форме | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Сия | Корреляция и ковариация — степень совместного движения | 8 | Мороженое и акулы / Ловушка r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | АбаБот | Основы анализа — предел, производная, интеграл | 9 | Диета с уменьшением h / Поезд цепного правила | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Ассистент Хару | Частные производные и градиент — наклоны по нескольким направлениям | 8 | Операция «спуск в тумане» / y на время замерзает! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Исследователь-дрозофила | Оптимизация — градиентный спуск и скорость обучения | 8 | Американские горки при скорости 1.1 / Улитка при α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Доцент | Собственные значения, собственные векторы и PCA — поиск главных осей данных | 8 | Упрямая стрелка / Сплющенное облако точек | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Итоги — справочник формул и практические примеры | 11 | Спор о формулах трёх X / Привратник ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Хару (путеводитель) | Содержание · поиск по справочнику · с чего начать | 125 | — | — |
| — | `practice/index.html` | шесть | Последняя глава · Практический полигон (`#shop` `#clinic` `#train` `#compress`, 12 миссий) | — | — | — |

## Папки
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Пересборка: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Проверка: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Авторское право
Исходные данные — инфографика математических заметок лаборатории (MATH-01~15). Имена персонажей, настройки и изображения не могут использоваться без разрешения правообладателя Ahn Sangsun. Числовые примеры приведены для пояснения и не являются основанием для медицинских, управленческих или инвестиционных решений.

---

<a id="vi"></a>

# Sổ tay toán — Nền tảng toán học cho trí tuệ nhân tạo

Đây là từ điển để tra cứu **mười lăm chương, 125 mục** toán học dùng trong trí tuệ nhân tạo. Dựa trên toàn bộ infographic sổ tay toán của phòng nghiên cứu **MATH-01 ~ MATH-15**, mỗi chương được các thành viên phòng nghiên cứu (tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·X1·X2·X3) thay nhau hướng dẫn. Cấu trúc và độ khó lấy [Bước đi đầu tiên với tọa độ](https://adminmrobo.github.io/hello_space_lab/index.html) làm mẫu, được viết để bắt đầu từ toán lớp 10.

- Trang: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html
- Văn bản · An Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Nếu muốn xem nội dung nền tảng dưới dạng câu chuyện trước: [Toán cho trí tuệ nhân tạo — gói dữ liệu, giải một lần](https://adminmrobo.github.io/math_for_ai_lab/) (trợ lý Haru đã giới thiệu trong mục lục)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì có trong mỗi chương
1. Câu hỏi tình huống của người hướng dẫn và "Gửi người mới — 3 dòng"
2. **Mục từ điển** — không bỏ sót hộp nào trong slide gốc: bằng lời trước · thử bằng số một lần · nhìn bằng toán phổ thông · trong AI · công thức (gấp lại)
3. **Hai tranh vui** (phong cách pixel 16-bit, hiện là tranh tạm — `docs/IMAGE_PROMPTS.md`)
4. **Phòng thí nghiệm** — một máy tính·đồ thị tương tác, tại sao phương pháp này / hộp công thức của Haru, định lý của tiến sĩ
5. **Góc phán đoán AI** — tìm chỗ sai trong câu trả lời vội vàng của AbaBot, quiz kiểm tra
6. **Phòng thực hành Colab** — ① prompt thực hành AI tạo sinh (sao chép) ② mã triển khai thực tế (mở trên Colab, .py/.ipynb) ③ kết quả chạy ④ bài tập so sánh
7. Tóm tắt · thẻ thuật ngữ · chỗ viết khác bản gốc · giới hạn · chỉ mục tri thức (#kg)·gói ontology (#export)

## Mười lăm chương
| Bản gốc | Tệp | Hướng dẫn | Tiêu đề | Mục | Tranh vui | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Tiến sĩ | Nền tảng toán — biến·biểu thức·hàm | 8 | Tủ quần áo của biến, sự cố chấp của hằng / Máy bán hàng hỏng không phải là hàm | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Trợ lý Haru | Nền tảng đại số tuyến tính — vô hướng·vector·ma trận | 9 | X2 bị chuyển vị / ma trận đơn vị là cái gương | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Trợ lý Ruồi giấm | Phép toán vector — cộng·tích vô hướng·độ dài·góc | 8 | Chiến tranh lạnh ở góc 90° / cuộc thi khoe độ dài | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Trợ lý AbaBot | Phép toán ma trận — nhân·chuyển vị·nghịch đảo | 8 | Vụ AB ≠ BA / lời nguyền định thức 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Hệ phương trình tuyến tính — Ax = b và hồi quy tuyến tính | 7 | Tình yêu đơn phương của hai đường song song / hai phương trình sinh đôi | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Nền tảng xác suất — biến cố·cộng·nhân | 8 | Biến cố lẻ ba lần liên tiếp / đếm hai lần mặt 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Xác suất có điều kiện và Bayes — niềm tin được sửa bởi thông tin mới | 8 | Phản bội của xét nghiệm 99% / niềm tin lớn lên nhờ bằng chứng | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Nền tảng thống kê — trung bình·phương sai·tứ phân vị | 8 | Điểm 100 kéo trung bình lên / trung bình bằng nhau mà không khí lớp hoàn toàn ngược | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Phân phối xác suất — nhị thức·Poisson·chuẩn | 9 | Dự báo Poisson của tổng đài / hàng xếp theo hình chuông | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Tương quan và hiệp phương sai — mức độ cùng biến thiên | 8 | Kem và cá mập / cái bẫy của r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Trợ lý AbaBot | Nền tảng vi tích phân — giới hạn·đạo hàm·tích phân | 9 | Ăn kiêng bằng cách giảm h / đoàn tàu quy tắc dây chuyền | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Trợ lý Haru | Đạo hàm riêng và gradient — độ dốc theo nhiều hướng | 8 | Chiến dịch xuống núi trong sương mù / y đóng băng tạm thời! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Trợ lý Ruồi giấm | Tối ưu — hạ gradient và tốc độ học | 8 | Tàu lượn của tốc độ học 1.1 / con sên của α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Tiến sĩ | Trị riêng·vector riêng và PCA — tìm trục chính của dữ liệu | 8 | Mũi tên cố chấp / đám mây điểm bị dẹt | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Tổng kết — bảng công thức và ví dụ thực hành | 11 | Cuộc giằng co công thức của bộ ba X / cửa ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (hướng dẫn) | Mục lục · tra cứu từ điển · nên xem trước | 125 | — | — |
| — | `practice/index.html` | Bốn | Trang cuối · Phòng luyện tập thực hành (`#shop` `#clinic` `#train` `#compress`, 12 nhiệm vụ) | — | — | — |

## Thư mục
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Dựng lại: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Kiểm tra: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Bản quyền
Dữ liệu gốc là infographic ghi chú toán của Viện nghiên cứu (MATH-01~15). Tên nhân vật, thiết lập và hình vẽ thuộc bản quyền của tác giả Ahn Sangsun, không được sử dụng khi chưa có sự cho phép. Các ví dụ số chỉ nhằm mục đích giải thích và không phải là căn cứ cho quyết định y tế, kinh doanh hay đầu tư.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 数学图鉴 — 人工智能的数学基础

这是一本可以按词查阅的图鉴，收录了人工智能用到的数学，共**十五章、125 个条目**。以研究所数学笔记信息图 **MATH-01 ~ MATH-15** 全部为基础，每章由研究所成员（博士·Haru·果蝇·算盘宝·西娅·茉雅·X1·X2·X3）轮流讲解。结构与难度以姊妹篇 [坐标入门](https://adminmrobo.github.io/hello_space_lab/index.html) 为范本，写成高中一年级数学即可开始的样子。

- 网站：https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html
- 文 · 安相善（(株)M-Robo 代表）· [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 想先用故事了解基础内容：[人工智能的数学 — 用数字装下，一次求解](https://adminmrobo.github.io/math_for_ai_lab/)（在目录中由助理 Haru 推荐）

## 语言

本系列有韩语原文和六个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，就会切换到该语言版本。若以译本地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 每章包含的内容
1. 讲解角色的情境提问与「给初次来访者的 — 三行」
2. **图鉴条目** — 原始幻灯片的方框一个不落：用话说 · 用数字试一次 · 用中学数学看 · 在 AI 里怎么用 · （可折叠的）公式
3. **两幅微笑画**（16 位像素风，目前为临时画作 — `docs/IMAGE_PROMPTS.md`）
4. **实验室** — 一个可亲手拨动的计算器·图表，为什么是这个方法 / Haru 的公式框，博士的定理
5. **AI 判断角** — 从算盘宝草率的答案中找出错误，确认小测验
6. **Colab 实习室** — ① 生成式 AI 实习提示词（可复制）② 实际实现代码（在 Colab 中打开，.py/.ipynb）③ 运行结果 ④ 对比作业
7. 总结 · 术语卡片 · 与原始资料不同之处 · 局限 · 知识索引（#kg）·本体论打包（#export）

## 十五章
| 原始资料 | 文件 | 导览 | 标题 | 条目 | 微笑画 | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 博士 | 数学基础 — 变量·式·函数 | 8 | 变量的衣柜，常数的固执 / 坏掉的自动售货机不是函数 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 助理 Haru | 线性代数基础 — 标量·向量·矩阵 | 9 | 被转置的 X2 / 单位矩阵是镜子 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 助理 果蝇 | 向量运算 — 加法·内积·长度·夹角 | 8 | 夹角 90° 的冷战 / 长度大赛 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 助理 算盘宝 | 矩阵运算 — 乘法·转置·逆矩阵 | 8 | AB ≠ BA 风波 / 行列式为 0 的诅咒 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 西娅 | 线性方程组 — Ax = b 与线性回归 | 7 | 平行线的单相思 / 双胞胎方程 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 概率基础 — 事件·加法·乘法 | 8 | 连续三次奇数的事件 / 数了两次的 2 点 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 茉雅 | 条件概率与贝叶斯 — 用新信息修正信念 | 8 | 99% 检验的背叛 / 靠证据成长的信念 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 统计基础 — 平均·方差·四分位 | 8 | 被 100 分拉高的平均 / 平均相同，班级气氛却截然相反 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 概率分布 — 二项·泊松·正态 | 9 | 呼叫中心的泊松预言 / 钟形排队 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 西娅 | 相关与协方差 — 一起变动的程度 | 8 | 冰淇淋与鲨鱼 / r = 0 的陷阱 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 助理 算盘宝 | 微积分基础 — 极限·导数·积分 | 9 | 缩小 h 的减肥法 / 链式法则火车 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 助理 Haru | 偏导数与梯度 — 多个方向的斜率 | 8 | 雾中下山行动 / y 暂时冻结！ | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 助理 果蝇 | 优化 — 梯度下降与学习率 | 8 | 学习率 1.1 的过山车 / α = 0.0001 的蜗牛 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 博士 | 特征值·特征向量与 PCA — 找出数据的主轴 | 8 | 固执的箭头 / 被压扁的点云 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 总复习 — 公式图鉴与实战示例 | 11 | X 三人组的公式拉锯 / ReLU 门卫 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru（导览） | 目录 · 图鉴检索 · 先看哪里 | 125 | — | — |
| — | `practice/index.html` | 四 | 最后一章 · 实战练习场（`#shop` `#clinic` `#train` `#compress`，共12个任务） | — | — | — |

## 文件夹
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

重新生成：`python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
检查：`python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 版权
原始资料为研究所数学笔记信息图（MATH-01~15）。角色名称、设定和插图未经版权所有者安尚善的许可不得使用。数字示例仅供说明，不作为医疗、经营或投资判断的依据。

---

<a id="en"></a>

# Math Guide for AI — The mathematical foundations for artificial intelligence

A reference book for the math used in AI, with **fifteen chapters and 125 entries**. Built on the lab's math-notes infographics **MATH-01 to MATH-15** in full, each chapter is guided in turn by a lab member (Dr., Haru, Fruit Fly, AbaBot, Sia, Moa, X1, X2, X3). Its structure and difficulty follow the sister series [First Steps in Coordinates](https://adminmrobo.github.io/hello_space_lab/index.html), written so that Grade 10 school math is enough to start.

- Site: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- To see the basics as a story first: [Mathematics for AI — Pack Data into Numbers, Solve It in One Go](https://adminmrobo.github.io/math_for_ai_lab/) (Haru recommends it from the contents page)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in your browser.
- Auto switch: when you first visit a Korean page, if your browser language is supported, you are moved to that language's version. If you arrive at a translated address, it opens as is.
- Add `?lang=en` (or a similar code) to the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## What each chapter contains
1. The guide's situational question and a "For first-time visitors — 3 lines" section
2. **Reference entries** — every box from the original slides: plain words first · one try with numbers · school math · how AI uses it · (folded) formula
3. **Two smiling pictures** (16-bit pixel style; temporary art for now — `docs/IMAGE_PROMPTS.md`)
4. **Lab** — one calculator or graph you move, why this method / Haru's formula box, Dr.'s theorem
5. **AI Judgment Corner** — find the mistakes in AbaBot's hasty answers, and take a quiz to check.
6. **Colab practice room** — ① generative-AI practice prompt (copy) ② working implementation code (open in Colab, .py/.ipynb) ③ run result ④ comparison exercise
7. Summary · glossary cards · where we wrote it differently from the original · limits · knowledge index (#kg) and ontology export (#export)

## Fifteen chapters
| Original | Files | Guide | Title | Entries | Smiling pictures | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doctor | Math basics — variables, expressions, functions | 8 | Variables in a wardrobe, constants with stubborn habits / A broken vending machine is not a function | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Assistant Haru | Linear algebra basics — scalars, vectors, matrices | 9 | X2 transposed / The identity matrix is a mirror | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruit Fly Researcher | Vector operations — addition, dot product, length, angle | 8 | The cold war at 90° / The length-bragging contest | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matrix operations — multiplication, transpose, inverse | 8 | The AB ≠ BA scandal / The curse of a zero determinant | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Linear systems — Ax = b and linear regression | 7 | A parallel line's one-sided love / Twin equations | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Probability basics — events, addition, multiplication | 8 | Three odd numbers in a row / Counting the 2 twice | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Conditional probability and Bayes — beliefs revised by new information | 8 | The betrayal of the 99% test / A belief that grows on evidence | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistics basics — mean, variance, quartiles | 8 | A 100 that dragged the average / Same average, opposite class mood | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Probability distributions — binomial, Poisson, normal | 9 | The Poisson forecast of a call center / Lining up in a bell curve | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Correlation and covariance — how much things move together | 8 | Ice cream and sharks / The trap of r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Calculus basics — limits, derivatives, integrals | 9 | A diet that shrinks h / The chain-rule train | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Assistant Haru | Partial derivatives and gradients — slopes in many directions | 8 | The downhill plan in fog / y freezes for a moment! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruit Fly Researcher | Optimization — gradient descent and learning rate | 8 | The rollercoaster of learning rate 1.1 / The snail of α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doctor | Eigenvalues, eigenvectors and PCA — finding the principal axes of data | 8 | The stubborn arrow / A flattened point cloud | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Summary — formula reference and worked examples | 11 | The tug-of-war between the three X's formulas / The ReLU gatekeeper | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (route guide) | Contents · reference search · where to start | 125 | — | — |
| — | `practice/index.html` | Four | Final chapter · Practice room (`#shop` `#clinic` `#train` `#compress`, 12 missions) | — | — | — |

## Folders
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Rebuild: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Checks: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Copyright
The source material is the lab's math notebook infographics (MATH-01 to 15). The character names, settings, and artwork belong to the copyright holder, Ahn Sangsun, and may not be used without permission. The numeric examples are for illustration only and are not a basis for medical, business, or investment decisions.

---

<a id="zh"></a>

# 数学图鉴 — 人工智能的数学基础

这是一本可以按词查阅的图鉴，收录了人工智能用到的数学，共**十五章、125 个条目**。以研究所数学笔记信息图 **MATH-01 ~ MATH-15** 全部为基础，每章由研究所成员（博士·Haru·果蝇·算盘宝·西娅·茉雅·X1·X2·X3）轮流讲解。结构与难度以姊妹篇 [坐标入门](https://adminmrobo.github.io/hello_space_lab/index.html) 为范本，写成高中一年级数学即可开始的样子。

- 网站：https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html
- 文 · 安相善（(株)M-Robo 代表）· [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 想先用故事了解基础内容：[人工智能的数学 — 用数字装下，一次求解](https://adminmrobo.github.io/math_for_ai_lab/)（在目录中由助理 Haru 推荐）

## 语言

本系列有韩语原文和六个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，就会切换到该语言版本。若以译本地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 每章包含的内容
1. 讲解角色的情境提问与「给初次来访者的 — 三行」
2. **图鉴条目** — 原始幻灯片的方框一个不落：用话说 · 用数字试一次 · 用中学数学看 · 在 AI 里怎么用 · （可折叠的）公式
3. **两幅微笑画**（16 位像素风，目前为临时画作 — `docs/IMAGE_PROMPTS.md`）
4. **实验室** — 一个可亲手拨动的计算器·图表，为什么是这个方法 / Haru 的公式框，博士的定理
5. **AI 判断角** — 从算盘宝草率的答案中找出错误，确认小测验
6. **Colab 实习室** — ① 生成式 AI 实习提示词（可复制）② 实际实现代码（在 Colab 中打开，.py/.ipynb）③ 运行结果 ④ 对比作业
7. 总结 · 术语卡片 · 与原始资料不同之处 · 局限 · 知识索引（#kg）·本体论打包（#export）

## 十五章
| 原始资料 | 文件 | 导览 | 标题 | 条目 | 微笑画 | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 博士 | 数学基础 — 变量·式·函数 | 8 | 变量的衣柜，常数的固执 / 坏掉的自动售货机不是函数 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 助理 Haru | 线性代数基础 — 标量·向量·矩阵 | 9 | 被转置的 X2 / 单位矩阵是镜子 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 助理 果蝇 | 向量运算 — 加法·内积·长度·夹角 | 8 | 夹角 90° 的冷战 / 长度大赛 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 助理 算盘宝 | 矩阵运算 — 乘法·转置·逆矩阵 | 8 | AB ≠ BA 风波 / 行列式为 0 的诅咒 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 西娅 | 线性方程组 — Ax = b 与线性回归 | 7 | 平行线的单相思 / 双胞胎方程 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 概率基础 — 事件·加法·乘法 | 8 | 连续三次奇数的事件 / 数了两次的 2 点 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 茉雅 | 条件概率与贝叶斯 — 用新信息修正信念 | 8 | 99% 检验的背叛 / 靠证据成长的信念 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 统计基础 — 平均·方差·四分位 | 8 | 被 100 分拉高的平均 / 平均相同，班级气氛却截然相反 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 概率分布 — 二项·泊松·正态 | 9 | 呼叫中心的泊松预言 / 钟形排队 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 西娅 | 相关与协方差 — 一起变动的程度 | 8 | 冰淇淋与鲨鱼 / r = 0 的陷阱 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 助理 算盘宝 | 微积分基础 — 极限·导数·积分 | 9 | 缩小 h 的减肥法 / 链式法则火车 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 助理 Haru | 偏导数与梯度 — 多个方向的斜率 | 8 | 雾中下山行动 / y 暂时冻结！ | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 助理 果蝇 | 优化 — 梯度下降与学习率 | 8 | 学习率 1.1 的过山车 / α = 0.0001 的蜗牛 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 博士 | 特征值·特征向量与 PCA — 找出数据的主轴 | 8 | 固执的箭头 / 被压扁的点云 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 总复习 — 公式图鉴与实战示例 | 11 | X 三人组的公式拉锯 / ReLU 门卫 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru（导览） | 目录 · 图鉴检索 · 先看哪里 | 125 | — | — |
| — | `practice/index.html` | 四 | 最后一章 · 实战练习场（`#shop` `#clinic` `#train` `#compress`，共12个任务） | — | — | — |

## 文件夹
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

重新生成：`python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
检查：`python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 版权
原始资料为研究所数学笔记信息图（MATH-01~15）。角色名称、设定和插图未经版权所有者安尚善的许可不得使用。数字示例仅供说明，不作为医疗、经营或投资判断的依据。

---

<a id="ja"></a>

# 数理図鑑 — AIのための数理的基礎

Ein Lexikon, in dem man die Mathematik nachschlagen kann, die in der KI verwendet wird — **fünfzehn Kapitel, 125 Einträge**. Es beruht auf der gesamten Laborquellnotiz **MATH-01 bis MATH-15**, und in jedem Kapitel führt das Laborteam (Dr., Haru, Fruchtfliege, Abacus, Sia, Moa, X1, X2, X3) reihum. Aufbau und Schwierigkeitsgrad orientieren sich am Schwesterprojekt [Erster Schritt zu Koordinaten](https://adminmrobo.github.io/hello_space_lab/index.html) und sind so geschrieben, dass man mit Mathematik aus der ersten Klasse der Oberstufe beginnen kann.

- Website: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html
- Text · Ahn Sangsun (Geschäftsführer der M-Robo GmbH) · [Über die Autorin bzw. den Autor](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Wenn Sie die Grundlagen zuerst als Geschichte sehen möchten: [Mathematik für KI — Mit Zahlen festhalten, in einem Zug lösen](https://adminmrobo.github.io/math_for_ai_lab/) (im Inhalt von Assistentin Haru empfohlen)

## Sprache

Diese Reihe ist im koreanischen Original und in sechs Fremdsprachfassungen verfügbar.

- Auswahl: Im Sprachauswahlfeld oben im Menü oder im 🌐-Banner unten rechts wählen. Die gewählte Sprache wird im Browser gespeichert.
- Automatischer Wechsel: Wer die koreanische Seite zum ersten Mal aufruft und dessen Browsersprache unterstützt wird, wird in die Sprachfassung umgeleitet. Wer über eine Übersetzungsadresse kommt, bleibt dort.
- Mit `?lang=en` am Ende der Adresse öffnet sich die Seite direkt in dieser Sprache.
- Dateien der Sprachfassungen haben das Muster `Name.Sprachcode.html`.

<!-- i18n:langtable -->
| Sprache | Dateiname | Direkt ansehen |
|---|---|---|
| 한국어 | `index.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Was in jedem Kapitel steckt
1. Die Situationsfrage der führenden Figur und „Für Neulinge — 3 Zeilen“
2. **Lexikoneinträge** — alle Kästen der Quellfolien ohne Auslassung: zuerst mit Worten · einmal mit Zahlen durchrechnen · aus Sicht der Schulmathematik · in der KI · (einklappbare) Formel
3. **Zwei lächelnde Bilder** (16-Bit-Pixelstil, derzeit Platzhalterbilder — `docs/IMAGE_PROMPTS.md`)
4. **Experimentierlabor** — ein Rechner oder Diagramm zum direkten Bewegen, warum diese Methode / Harus Formelkasten, Dr.s Lehrsatz
5. **KI-Urteilsecke** — Fehlerfindung in den voreiligen Antworten von Abacus, Kontrollquiz
6. **Colab-Übungsraum** — ① Übungs-Prompt für generative KI (zum Kopieren) ② tatsächlich lauffähiger Code (in Colab öffnen, .py/.ipynb) ③ Ausgabe ④ Vergleichsauftrag
7. Zusammenfassung · Begriffskarten · Abweichungen von der Quelle · Grenzen · Wissensindex (#kg) · Ontologie-Paket (#export)

## Fünfzehn Kapitel
| Quelle | ファイル | Führung | Titel | Einträge | Lächelnde Bilder | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Dr. | Grundlagen der Mathematik — Variablen, Terme, Funktionen | 8 | Der Kleiderschrank der Variablen, der Eigensinn der Konstanten / Ein kaputter Automat ist keine Funktion | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Haru | Grundlagen der linearen Algebra — Skalare, Vektoren, Matrizen | 9 | Das transponierte X2 / Die Einheitsmatrix ist ein Spiegel | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruchtfliege | Vektoroperationen — Addition, inneres Produkt, Länge, Winkel | 8 | Der Kälte-Krieg bei 90° / Der Wettbewerb um die Länge | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Abacus | Matrixoperationen — Multiplikation, Transposition, Inverse | 8 | Das AB ≠ BA-Durcheinander / Der Fluch der Determinante 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Lineare Gleichungssysteme — Ax = b und lineare Regression | 7 | Die einseitige Liebe der Parallelen / Zwillingsgleichungen | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Grundlagen der Wahrscheinlichkeit — Ereignisse, Addition, Multiplikation | 8 | Dreimal hintereinander ungerade / Die zweimal gezählte 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Bedingte Wahrscheinlichkeit und Bayes — Überzeugungen, die sich mit neuer Information ändern | 8 | Der Verrat des 99-%-Tests / Eine Überzeugung, die von Belegen lebt | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Grundlagen der Statistik — Mittelwert, Varianz, Quartile | 8 | Die 100 Punkte, die den Schnitt verzerren / Gleicher Schnitt, gegensätzliche Stimmung in der Klasse | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Wahrscheinlichkeitsverteilungen — Binomial, Poisson, Normal | 9 | Die Poisson-Prophezeiung des Callcenters / Die glockenförmige Warteschlange | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Korrelation und Kovarianz — wie stark Größen gemeinsam schwanken | 8 | Eiscreme und Haie / Die Falle von r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Abacus | Grundlagen der Analysis — Grenzwert, Ableitung, Integral | 9 | Diät mit kleiner werdendem h / Die Kettenregel als Zug | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Haru | Partielle Ableitungen und Gradient — Steigungen in mehreren Richtungen | 8 | Der Abstieg im Nebel / y friert kurz ein! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruchtfliege | Optimierung — Gradientenabstieg und Lernrate | 8 | Die Achterbahn bei Lernrate 1,1 / Die Schnecke bei α = 0,0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Dr. | Eigenwerte, Eigenvektoren und PCA — die Hauptachsen der Daten finden | 8 | Der eigensinnige Pfeil / Die plattgedrückte Punktwolke | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Gesamtübersicht — Formelreferenz und praktische Beispiele | 11 | Das Seilziehen der X-Trio-Formeln / Der ReLU-Türsteher | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (Wegweiser) | Inhalt · Lexikonsuche · Zuerst hier lesen | 125 | — | — |
| — | `practice/index.html` | Sechs | 最終章 · 実践練習場（`#shop` `#clinic` `#train` `#compress`、ミッション12個） | — | — | — |

## フォルダ
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

作り直し: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
検査: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 著作権
原資料は研究所の数学ノートのインフォグラフィック（MATH-01〜15）です。キャラクターの名前・設定・絵は著作権者のアン・サンソン（Ahn Sangsun）の許可なく使用できません。数値例は説明用であり、医療・経営・投資の判断の根拠ではありません。

---

<a id="uz"></a>

# Matematik lugʻat — Sun'iy intellekt uchun matematik asoslar

Sun'iy intellektda ishlatiladigan matematikani **oʻn besh bob, 125 ta modda**da qidirib koʻradigan lugʻat. Tadqiqot laboratoriyasining matematik daftar infografikasi **MATH-01 ~ MATH-15** toʻliq asos qilingan; har bobda tadqiqot xodimlari (Doktor, Haru, pashsha, AbaBot, Sena, Moa, X1, X2, X3) navbatma-navbat tushuntiradi. Tuzilishi va darajasi qoʻshni [Koordinatalar birinchi qadami](https://adminmrobo.github.io/hello_space_lab/index.html) seriyasidan namuna olingan, 9-sinf algebra bilan boshlash mumkin qilib yozilgan.

- Sayt: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Asosiy mazmunni avval hikoya shaklida koʻrish uchun: [Sun'iy intellekt uchun matematika — soʻzlar bilan jamlab, bir zarbda yechish](https://adminmrobo.github.io/math_for_ai_lab/) (mundarijada Yordamchi Haru tavsiya qiladi)

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nashrda koʻriladi.

- Tanlash: sahifa yuqori menyusidagi 🌐 til tanlash ro'yxati yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Hoziroq ko‘rish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Har bobda nimalar bor
1. Yoʻriqnoma xodimining vaziyat savoli va «Birinchi marta kelganlarga — 3 qator»
2. **Lugʻat moddalari** — asl slaydlardagi hech bir qutini tashlamasdan: avval soʻz bilan · sonda bir marta sinab koʻring · maktab matematikasi bilan · AIda · (yigʻiladigan) formula
3. **Kulgili rasm 2 ta** (16 bitli piksel uslubi, hozircha vaqtinchalik rasm — `docs/IMAGE_PROMPTS.md`)
4. **Tajriba stendi** — oʻzingiz harakatlantiradigan hisoblagich yoki grafik 1 ta, nega bu usul / Haruning formula qutisi, Doktorning teoremasi
5. **AI hukm burchagi** — AbaBotning shoshqaloq javobidagi xatoni topish, tekshiruv savollari
6. **Colab mashgʻulot xonasi** — ① generativ AI uchun mashq soʻrovi (nusxalash) ② amaldagi kod (Colabda ochish, .py/.ipynb) ③ bajarish natijasi ④ solishtirish vazifasi
7. Xulosa · tushunchalar kartochkasi · asl nusxadan farq · cheklov · bilimlar indeksi (#kg) · ontologiya toʻplami (#export)

## Oʻn besh bob
| Asl nusxa | Fayllar | Yoʻriqnoma | Sarlavha | Moddalar | Kulgili rasm | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doktor | Matematik asoslar — oʻzgaruvchi, ifoda, funksiya | 8 | Oʻzgaruvchilar javonchasi va doimiylarning qaysarligi / Buzilgan avtomat funksiya emas | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Yordamchi Haru | Chiziqli algebra asoslari — skalyar, vektor, matritsa | 9 | Transpozitsiya qilingan X2 / Birlik matritsa — ko'zgu | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Yordamchi pashsha | Vektor amallari — qoʻshish, ichki koʻpaytma, uzunlik, burchak | 8 | 90° burchakdagi sovuq urush / Uzunlik tanlovi | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matritsa amallari — koʻpaytma, transpozitsiya, teskari matritsa | 8 | AB ≠ BA janjali / Determinant 0 la'nati | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sena | Chiziqli tenglamalar sistemasi — Ax = b va chiziqli regressiya | 7 | Parallel chiziqlarning yashirin muhabbati / Egizak tenglamalar | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Ehtimollik asoslari — hodisa, qoʻshish, koʻpaytma | 8 | Uch marta ketma-ket toq hodisa / Ikki marta sanalgan 2-raqam | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Shartli ehtimollik va Bayes — yangi maʼlumot bilan tuzatiladigan ishonch | 8 | 99% tekshiruvning xiyonati / Dalil bilan oʻsadigan ishonch | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistika asoslari — oʻrtacha, dispersiya, kvartil | 8 | Oʻrtachani tortib ketgan 100 ball / Oʻrtacha bir xil, sinf ruhi aksincha | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Ehtimollik taqsimotlari — binomial, Puasson, normal | 9 | Call-markazning Puasson bashorati / Qoʻngʻiroq shaklidagi navbat | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sena | Korrelyatsiya va kovariatsiya — birgalikda oʻzgarish darajasi | 8 | Muz krem va akula / r = 0 tuzogʻi | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Differensial hisob asoslari — limit, hosila, integral | 9 | h ni kamaytirish diyeti / Zanjir qoidasi poyezdi | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Yordamchi Haru | Xususiy hosila va gradient — bir necha yoʻnalishdagi qiyalik | 8 | Tuman ichida pastga tushish / y bir zumga muz! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Yordamchi pashsha | Optimallashtirish — gradient tushishi va oʻrganish tezligi | 8 | Oʻrganish tezligi 1.1 bilan rollercoaster / α = 0.0001 salyangoz | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doktor | Xos qiymatlar, xos vektorlar va PCA — maʼlumotning asosiy oʻqini topish | 8 | Qaysar strelka / Yassilashgan nuqtalar buluti | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Umumiy takror — formulalar lugʻati va amaliy misollar | 11 | X uchligining formula tortishuvi / ReLU darvozabon | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (yoʻl boshlovchi) | Mundarija · lugʻatdan qidirish · avval qarash joylari | 125 | — | — |
| — | `practice/index.html` | toʻrt | Oxirgi bob · Amaliy mashq zali (`#shop` `#clinic` `#train` `#compress`, 12 ta topshiriq) | — | — | — |

## Papka
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Qayta yaratish: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Tekshiruv: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Mualliflik huquqi
Manba ma'lumotlari — tadqiqot laboratoriyasining matematik eslatma infografikasi (MATH-01~15). Personajlar nomi, sozlamalari va rasmlari huquq egasi Ahn Sangsun ruxsatisiz ishlatilishi mumkin emas. Raqamli misollar tushuntirish uchun berilgan va tibbiy, tijorat yoki investitsiya qarorlari uchun asos bo'lmaydi.

---

<a id="ru"></a>

# Каталог математики — математическая основа искусственного интеллекта

Справочник математики, которая используется в ИИ: **пятнадцать глав, 125 статей**. Основан на **MATH-01 ~ MATH-15** — всех инфографиках математического конспекта лаборатории. В каждой главе сотрудники (Доктор, Хару, Дрозофила, АбаБот, Сия, Моа, X1, X2, X3) ведут по очереди. Структура и уровень сложности взяты с сестринской серии [«Координаты: первый шаг»](https://adminmrobo.github.io/hello_space_lab/index.html), написано так, чтобы можно было начать с курса алгебры 9 класса.

- Сайт: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html
- Текст · Ан Сангсун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Чтобы сначала увидеть базу в виде истории: [Математика для ИИ — сохраняем числа и решаем за один раз](https://adminmrobo.github.io/math_for_ai_lab/) (в содержании рекомендует ассистент Хару)

## Язык

Эта серия доступна на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Что есть в каждой главе
1. Вопрос ведущего из ситуации и «Для тех, кто впервые — 3 строки»
2. **Статьи справочника** — все блоки исходного слайда без пропусков: сначала словами · один раз числами · школьная математика · ИИ · (свёрнутые) формулы
3. **Две смешные картинки** (пиксель-арт 16 бит; пока временные — `docs/IMAGE_PROMPTS.md`)
4. **Лаборатория** — калькулятор или график, который двигается; зачем этот метод / формула Хару; вывод Доктора
5. **Угол «Суждение ИИ»** — ищем ошибку в поспешном ответе АбаБота, квиз для проверки
6. **Комната Colab** — ① промпт для генеративного ИИ (копировать) ② реализованный код (открыть в Colab, .py/.ipynb) ③ результат запуска ④ задание на сравнение
7. Итоги · карточки терминов · где написано иначе, чем в исходнике · ограничения · указатель знаний (#kg) · пакет онтологии (#export)

## пятнадцать глав
| исходник | Файлы | ведущий | название | статьи | смешные картинки | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Доцент | Основы математики — переменные, выражения, функции | 8 | Шкаф переменных и упрямство констант / Сломанный автомат не функция | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Ассистент Хару | Основы линейной алгебры — скаляры, векторы, матрицы | 9 | X2, которую транспонировали / Единичная матрица — зеркало | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Исследователь-дрозофила | Векторные операции — сложение, скалярное произведение, длина, угол | 8 | Холодная война на угле 90° / Соревнование по длине | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | АбаБот | Матричные операции — умножение, транспонирование, обратная матрица | 8 | Скандал из-за AB ≠ BA / Проклятие нулевого определителя | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Сия | Системы линейных уравнений — Ax = b и линейная регрессия | 7 | Безнадёжная любовь параллельных прямых / Близнецы-уравнения | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Основы вероятности — события, сложение, умножение | 8 | Три нечётных подряд / Считали дважды — двойка | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Моа | Условная вероятность и Байес — убеждения, которые меняют новые сведения | 8 | Предательство теста 99% / Вера, которая растёт на доказательствах | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Основы статистики — среднее, дисперсия, квартили | 8 | Средний балл тянут 100 баллов / среднее одинаковое, а настроение в классе совершенно противоположное | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Распределения вероятностей — биномиальное, Пуассона, нормальное | 9 | Предсказание колл-центра по Пуассону / Очередь в колокольчатой форме | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Сия | Корреляция и ковариация — степень совместного движения | 8 | Мороженое и акулы / Ловушка r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | АбаБот | Основы анализа — предел, производная, интеграл | 9 | Диета с уменьшением h / Поезд цепного правила | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Ассистент Хару | Частные производные и градиент — наклоны по нескольким направлениям | 8 | Операция «спуск в тумане» / y на время замерзает! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Исследователь-дрозофила | Оптимизация — градиентный спуск и скорость обучения | 8 | Американские горки при скорости 1.1 / Улитка при α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Доцент | Собственные значения, собственные векторы и PCA — поиск главных осей данных | 8 | Упрямая стрелка / Сплющенное облако точек | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Итоги — справочник формул и практические примеры | 11 | Спор о формулах трёх X / Привратник ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Хару (путеводитель) | Содержание · поиск по справочнику · с чего начать | 125 | — | — |
| — | `practice/index.html` | шесть | Последняя глава · Практический полигон (`#shop` `#clinic` `#train` `#compress`, 12 миссий) | — | — | — |

## Папки
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Пересборка: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Проверка: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Авторское право
Исходные данные — инфографика математических заметок лаборатории (MATH-01~15). Имена персонажей, настройки и изображения не могут использоваться без разрешения правообладателя Ahn Sangsun. Числовые примеры приведены для пояснения и не являются основанием для медицинских, управленческих или инвестиционных решений.

---

<a id="vi"></a>

# Sổ tay toán — Nền tảng toán học cho trí tuệ nhân tạo

Đây là từ điển để tra cứu **mười lăm chương, 125 mục** toán học dùng trong trí tuệ nhân tạo. Dựa trên toàn bộ infographic sổ tay toán của phòng nghiên cứu **MATH-01 ~ MATH-15**, mỗi chương được các thành viên phòng nghiên cứu (tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·X1·X2·X3) thay nhau hướng dẫn. Cấu trúc và độ khó lấy [Bước đi đầu tiên với tọa độ](https://adminmrobo.github.io/hello_space_lab/index.html) làm mẫu, được viết để bắt đầu từ toán lớp 10.

- Trang: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html
- Văn bản · An Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Nếu muốn xem nội dung nền tảng dưới dạng câu chuyện trước: [Toán cho trí tuệ nhân tạo — gói dữ liệu, giải một lần](https://adminmrobo.github.io/math_for_ai_lab/) (trợ lý Haru đã giới thiệu trong mục lục)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì có trong mỗi chương
1. Câu hỏi tình huống của người hướng dẫn và "Gửi người mới — 3 dòng"
2. **Mục từ điển** — không bỏ sót hộp nào trong slide gốc: bằng lời trước · thử bằng số một lần · nhìn bằng toán phổ thông · trong AI · công thức (gấp lại)
3. **Hai tranh vui** (phong cách pixel 16-bit, hiện là tranh tạm — `docs/IMAGE_PROMPTS.md`)
4. **Phòng thí nghiệm** — một máy tính·đồ thị tương tác, tại sao phương pháp này / hộp công thức của Haru, định lý của tiến sĩ
5. **Góc phán đoán AI** — tìm chỗ sai trong câu trả lời vội vàng của AbaBot, quiz kiểm tra
6. **Phòng thực hành Colab** — ① prompt thực hành AI tạo sinh (sao chép) ② mã triển khai thực tế (mở trên Colab, .py/.ipynb) ③ kết quả chạy ④ bài tập so sánh
7. Tóm tắt · thẻ thuật ngữ · chỗ viết khác bản gốc · giới hạn · chỉ mục tri thức (#kg)·gói ontology (#export)

## Mười lăm chương
| Bản gốc | Tệp | Hướng dẫn | Tiêu đề | Mục | Tranh vui | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Tiến sĩ | Nền tảng toán — biến·biểu thức·hàm | 8 | Tủ quần áo của biến, sự cố chấp của hằng / Máy bán hàng hỏng không phải là hàm | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Trợ lý Haru | Nền tảng đại số tuyến tính — vô hướng·vector·ma trận | 9 | X2 bị chuyển vị / ma trận đơn vị là cái gương | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Trợ lý Ruồi giấm | Phép toán vector — cộng·tích vô hướng·độ dài·góc | 8 | Chiến tranh lạnh ở góc 90° / cuộc thi khoe độ dài | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Trợ lý AbaBot | Phép toán ma trận — nhân·chuyển vị·nghịch đảo | 8 | Vụ AB ≠ BA / lời nguyền định thức 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Hệ phương trình tuyến tính — Ax = b và hồi quy tuyến tính | 7 | Tình yêu đơn phương của hai đường song song / hai phương trình sinh đôi | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Nền tảng xác suất — biến cố·cộng·nhân | 8 | Biến cố lẻ ba lần liên tiếp / đếm hai lần mặt 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Xác suất có điều kiện và Bayes — niềm tin được sửa bởi thông tin mới | 8 | Phản bội của xét nghiệm 99% / niềm tin lớn lên nhờ bằng chứng | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Nền tảng thống kê — trung bình·phương sai·tứ phân vị | 8 | Điểm 100 kéo trung bình lên / trung bình bằng nhau mà không khí lớp hoàn toàn ngược | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Phân phối xác suất — nhị thức·Poisson·chuẩn | 9 | Dự báo Poisson của tổng đài / hàng xếp theo hình chuông | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Tương quan và hiệp phương sai — mức độ cùng biến thiên | 8 | Kem và cá mập / cái bẫy của r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Trợ lý AbaBot | Nền tảng vi tích phân — giới hạn·đạo hàm·tích phân | 9 | Ăn kiêng bằng cách giảm h / đoàn tàu quy tắc dây chuyền | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Trợ lý Haru | Đạo hàm riêng và gradient — độ dốc theo nhiều hướng | 8 | Chiến dịch xuống núi trong sương mù / y đóng băng tạm thời! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Trợ lý Ruồi giấm | Tối ưu — hạ gradient và tốc độ học | 8 | Tàu lượn của tốc độ học 1.1 / con sên của α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Tiến sĩ | Trị riêng·vector riêng và PCA — tìm trục chính của dữ liệu | 8 | Mũi tên cố chấp / đám mây điểm bị dẹt | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Tổng kết — bảng công thức và ví dụ thực hành | 11 | Cuộc giằng co công thức của bộ ba X / cửa ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (hướng dẫn) | Mục lục · tra cứu từ điển · nên xem trước | 125 | — | — |
| — | `practice/index.html` | Bốn | Trang cuối · Phòng luyện tập thực hành (`#shop` `#clinic` `#train` `#compress`, 12 nhiệm vụ) | — | — | — |

## Thư mục
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Dựng lại: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Kiểm tra: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Bản quyền
Dữ liệu gốc là infographic ghi chú toán của Viện nghiên cứu (MATH-01~15). Tên nhân vật, thiết lập và hình vẽ thuộc bản quyền của tác giả Ahn Sangsun, không được sử dụng khi chưa có sự cho phép. Các ví dụ số chỉ nhằm mục đích giải thích và không phải là căn cứ cho quyết định y tế, kinh doanh hay đầu tư.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 数理図鑑 — AIのための数理的基礎

Ein Lexikon, in dem man die Mathematik nachschlagen kann, die in der KI verwendet wird — **fünfzehn Kapitel, 125 Einträge**. Es beruht auf der gesamten Laborquellnotiz **MATH-01 bis MATH-15**, und in jedem Kapitel führt das Laborteam (Dr., Haru, Fruchtfliege, Abacus, Sia, Moa, X1, X2, X3) reihum. Aufbau und Schwierigkeitsgrad orientieren sich am Schwesterprojekt [Erster Schritt zu Koordinaten](https://adminmrobo.github.io/hello_space_lab/index.html) und sind so geschrieben, dass man mit Mathematik aus der ersten Klasse der Oberstufe beginnen kann.

- Website: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html
- Text · Ahn Sangsun (Geschäftsführer der M-Robo GmbH) · [Über die Autorin bzw. den Autor](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Wenn Sie die Grundlagen zuerst als Geschichte sehen möchten: [Mathematik für KI — Mit Zahlen festhalten, in einem Zug lösen](https://adminmrobo.github.io/math_for_ai_lab/) (im Inhalt von Assistentin Haru empfohlen)

## Sprache

Diese Reihe ist im koreanischen Original und in sechs Fremdsprachfassungen verfügbar.

- Auswahl: Im Sprachauswahlfeld oben im Menü oder im 🌐-Banner unten rechts wählen. Die gewählte Sprache wird im Browser gespeichert.
- Automatischer Wechsel: Wer die koreanische Seite zum ersten Mal aufruft und dessen Browsersprache unterstützt wird, wird in die Sprachfassung umgeleitet. Wer über eine Übersetzungsadresse kommt, bleibt dort.
- Mit `?lang=en` am Ende der Adresse öffnet sich die Seite direkt in dieser Sprache.
- Dateien der Sprachfassungen haben das Muster `Name.Sprachcode.html`.

<!-- i18n:langtable -->
| Sprache | Dateiname | Direkt ansehen |
|---|---|---|
| 한국어 | `index.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Was in jedem Kapitel steckt
1. Die Situationsfrage der führenden Figur und „Für Neulinge — 3 Zeilen“
2. **Lexikoneinträge** — alle Kästen der Quellfolien ohne Auslassung: zuerst mit Worten · einmal mit Zahlen durchrechnen · aus Sicht der Schulmathematik · in der KI · (einklappbare) Formel
3. **Zwei lächelnde Bilder** (16-Bit-Pixelstil, derzeit Platzhalterbilder — `docs/IMAGE_PROMPTS.md`)
4. **Experimentierlabor** — ein Rechner oder Diagramm zum direkten Bewegen, warum diese Methode / Harus Formelkasten, Dr.s Lehrsatz
5. **KI-Urteilsecke** — Fehlerfindung in den voreiligen Antworten von Abacus, Kontrollquiz
6. **Colab-Übungsraum** — ① Übungs-Prompt für generative KI (zum Kopieren) ② tatsächlich lauffähiger Code (in Colab öffnen, .py/.ipynb) ③ Ausgabe ④ Vergleichsauftrag
7. Zusammenfassung · Begriffskarten · Abweichungen von der Quelle · Grenzen · Wissensindex (#kg) · Ontologie-Paket (#export)

## Fünfzehn Kapitel
| Quelle | ファイル | Führung | Titel | Einträge | Lächelnde Bilder | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Dr. | Grundlagen der Mathematik — Variablen, Terme, Funktionen | 8 | Der Kleiderschrank der Variablen, der Eigensinn der Konstanten / Ein kaputter Automat ist keine Funktion | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Haru | Grundlagen der linearen Algebra — Skalare, Vektoren, Matrizen | 9 | Das transponierte X2 / Die Einheitsmatrix ist ein Spiegel | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruchtfliege | Vektoroperationen — Addition, inneres Produkt, Länge, Winkel | 8 | Der Kälte-Krieg bei 90° / Der Wettbewerb um die Länge | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Abacus | Matrixoperationen — Multiplikation, Transposition, Inverse | 8 | Das AB ≠ BA-Durcheinander / Der Fluch der Determinante 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Lineare Gleichungssysteme — Ax = b und lineare Regression | 7 | Die einseitige Liebe der Parallelen / Zwillingsgleichungen | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Grundlagen der Wahrscheinlichkeit — Ereignisse, Addition, Multiplikation | 8 | Dreimal hintereinander ungerade / Die zweimal gezählte 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Bedingte Wahrscheinlichkeit und Bayes — Überzeugungen, die sich mit neuer Information ändern | 8 | Der Verrat des 99-%-Tests / Eine Überzeugung, die von Belegen lebt | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Grundlagen der Statistik — Mittelwert, Varianz, Quartile | 8 | Die 100 Punkte, die den Schnitt verzerren / Gleicher Schnitt, gegensätzliche Stimmung in der Klasse | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Wahrscheinlichkeitsverteilungen — Binomial, Poisson, Normal | 9 | Die Poisson-Prophezeiung des Callcenters / Die glockenförmige Warteschlange | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Korrelation und Kovarianz — wie stark Größen gemeinsam schwanken | 8 | Eiscreme und Haie / Die Falle von r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Abacus | Grundlagen der Analysis — Grenzwert, Ableitung, Integral | 9 | Diät mit kleiner werdendem h / Die Kettenregel als Zug | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Haru | Partielle Ableitungen und Gradient — Steigungen in mehreren Richtungen | 8 | Der Abstieg im Nebel / y friert kurz ein! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruchtfliege | Optimierung — Gradientenabstieg und Lernrate | 8 | Die Achterbahn bei Lernrate 1,1 / Die Schnecke bei α = 0,0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Dr. | Eigenwerte, Eigenvektoren und PCA — die Hauptachsen der Daten finden | 8 | Der eigensinnige Pfeil / Die plattgedrückte Punktwolke | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Gesamtübersicht — Formelreferenz und praktische Beispiele | 11 | Das Seilziehen der X-Trio-Formeln / Der ReLU-Türsteher | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (Wegweiser) | Inhalt · Lexikonsuche · Zuerst hier lesen | 125 | — | — |
| — | `practice/index.html` | Sechs | 最終章 · 実践練習場（`#shop` `#clinic` `#train` `#compress`、ミッション12個） | — | — | — |

## フォルダ
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

作り直し: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
検査: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 著作権
原資料は研究所の数学ノートのインフォグラフィック（MATH-01〜15）です。キャラクターの名前・設定・絵は著作権者のアン・サンソン（Ahn Sangsun）の許可なく使用できません。数値例は説明用であり、医療・経営・投資の判断の根拠ではありません。

---

<a id="en"></a>

# Math Guide for AI — The mathematical foundations for artificial intelligence

A reference book for the math used in AI, with **fifteen chapters and 125 entries**. Built on the lab's math-notes infographics **MATH-01 to MATH-15** in full, each chapter is guided in turn by a lab member (Dr., Haru, Fruit Fly, AbaBot, Sia, Moa, X1, X2, X3). Its structure and difficulty follow the sister series [First Steps in Coordinates](https://adminmrobo.github.io/hello_space_lab/index.html), written so that Grade 10 school math is enough to start.

- Site: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- To see the basics as a story first: [Mathematics for AI — Pack Data into Numbers, Solve It in One Go](https://adminmrobo.github.io/math_for_ai_lab/) (Haru recommends it from the contents page)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in your browser.
- Auto switch: when you first visit a Korean page, if your browser language is supported, you are moved to that language's version. If you arrive at a translated address, it opens as is.
- Add `?lang=en` (or a similar code) to the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## What each chapter contains
1. The guide's situational question and a "For first-time visitors — 3 lines" section
2. **Reference entries** — every box from the original slides: plain words first · one try with numbers · school math · how AI uses it · (folded) formula
3. **Two smiling pictures** (16-bit pixel style; temporary art for now — `docs/IMAGE_PROMPTS.md`)
4. **Lab** — one calculator or graph you move, why this method / Haru's formula box, Dr.'s theorem
5. **AI Judgment Corner** — find the mistakes in AbaBot's hasty answers, and take a quiz to check.
6. **Colab practice room** — ① generative-AI practice prompt (copy) ② working implementation code (open in Colab, .py/.ipynb) ③ run result ④ comparison exercise
7. Summary · glossary cards · where we wrote it differently from the original · limits · knowledge index (#kg) and ontology export (#export)

## Fifteen chapters
| Original | Files | Guide | Title | Entries | Smiling pictures | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doctor | Math basics — variables, expressions, functions | 8 | Variables in a wardrobe, constants with stubborn habits / A broken vending machine is not a function | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Assistant Haru | Linear algebra basics — scalars, vectors, matrices | 9 | X2 transposed / The identity matrix is a mirror | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruit Fly Researcher | Vector operations — addition, dot product, length, angle | 8 | The cold war at 90° / The length-bragging contest | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matrix operations — multiplication, transpose, inverse | 8 | The AB ≠ BA scandal / The curse of a zero determinant | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Linear systems — Ax = b and linear regression | 7 | A parallel line's one-sided love / Twin equations | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Probability basics — events, addition, multiplication | 8 | Three odd numbers in a row / Counting the 2 twice | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Conditional probability and Bayes — beliefs revised by new information | 8 | The betrayal of the 99% test / A belief that grows on evidence | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistics basics — mean, variance, quartiles | 8 | A 100 that dragged the average / Same average, opposite class mood | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Probability distributions — binomial, Poisson, normal | 9 | The Poisson forecast of a call center / Lining up in a bell curve | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Correlation and covariance — how much things move together | 8 | Ice cream and sharks / The trap of r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Calculus basics — limits, derivatives, integrals | 9 | A diet that shrinks h / The chain-rule train | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Assistant Haru | Partial derivatives and gradients — slopes in many directions | 8 | The downhill plan in fog / y freezes for a moment! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruit Fly Researcher | Optimization — gradient descent and learning rate | 8 | The rollercoaster of learning rate 1.1 / The snail of α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doctor | Eigenvalues, eigenvectors and PCA — finding the principal axes of data | 8 | The stubborn arrow / A flattened point cloud | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Summary — formula reference and worked examples | 11 | The tug-of-war between the three X's formulas / The ReLU gatekeeper | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (route guide) | Contents · reference search · where to start | 125 | — | — |
| — | `practice/index.html` | Four | Final chapter · Practice room (`#shop` `#clinic` `#train` `#compress`, 12 missions) | — | — | — |

## Folders
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Rebuild: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Checks: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Copyright
The source material is the lab's math notebook infographics (MATH-01 to 15). The character names, settings, and artwork belong to the copyright holder, Ahn Sangsun, and may not be used without permission. The numeric examples are for illustration only and are not a basis for medical, business, or investment decisions.

---

<a id="zh"></a>

# 数学图鉴 — 人工智能的数学基础

这是一本可以按词查阅的图鉴，收录了人工智能用到的数学，共**十五章、125 个条目**。以研究所数学笔记信息图 **MATH-01 ~ MATH-15** 全部为基础，每章由研究所成员（博士·Haru·果蝇·算盘宝·西娅·茉雅·X1·X2·X3）轮流讲解。结构与难度以姊妹篇 [坐标入门](https://adminmrobo.github.io/hello_space_lab/index.html) 为范本，写成高中一年级数学即可开始的样子。

- 网站：https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html
- 文 · 安相善（(株)M-Robo 代表）· [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 想先用故事了解基础内容：[人工智能的数学 — 用数字装下，一次求解](https://adminmrobo.github.io/math_for_ai_lab/)（在目录中由助理 Haru 推荐）

## 语言

本系列有韩语原文和六个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，就会切换到该语言版本。若以译本地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 每章包含的内容
1. 讲解角色的情境提问与「给初次来访者的 — 三行」
2. **图鉴条目** — 原始幻灯片的方框一个不落：用话说 · 用数字试一次 · 用中学数学看 · 在 AI 里怎么用 · （可折叠的）公式
3. **两幅微笑画**（16 位像素风，目前为临时画作 — `docs/IMAGE_PROMPTS.md`）
4. **实验室** — 一个可亲手拨动的计算器·图表，为什么是这个方法 / Haru 的公式框，博士的定理
5. **AI 判断角** — 从算盘宝草率的答案中找出错误，确认小测验
6. **Colab 实习室** — ① 生成式 AI 实习提示词（可复制）② 实际实现代码（在 Colab 中打开，.py/.ipynb）③ 运行结果 ④ 对比作业
7. 总结 · 术语卡片 · 与原始资料不同之处 · 局限 · 知识索引（#kg）·本体论打包（#export）

## 十五章
| 原始资料 | 文件 | 导览 | 标题 | 条目 | 微笑画 | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 博士 | 数学基础 — 变量·式·函数 | 8 | 变量的衣柜，常数的固执 / 坏掉的自动售货机不是函数 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 助理 Haru | 线性代数基础 — 标量·向量·矩阵 | 9 | 被转置的 X2 / 单位矩阵是镜子 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 助理 果蝇 | 向量运算 — 加法·内积·长度·夹角 | 8 | 夹角 90° 的冷战 / 长度大赛 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 助理 算盘宝 | 矩阵运算 — 乘法·转置·逆矩阵 | 8 | AB ≠ BA 风波 / 行列式为 0 的诅咒 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 西娅 | 线性方程组 — Ax = b 与线性回归 | 7 | 平行线的单相思 / 双胞胎方程 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 概率基础 — 事件·加法·乘法 | 8 | 连续三次奇数的事件 / 数了两次的 2 点 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 茉雅 | 条件概率与贝叶斯 — 用新信息修正信念 | 8 | 99% 检验的背叛 / 靠证据成长的信念 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 统计基础 — 平均·方差·四分位 | 8 | 被 100 分拉高的平均 / 平均相同，班级气氛却截然相反 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 概率分布 — 二项·泊松·正态 | 9 | 呼叫中心的泊松预言 / 钟形排队 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 西娅 | 相关与协方差 — 一起变动的程度 | 8 | 冰淇淋与鲨鱼 / r = 0 的陷阱 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 助理 算盘宝 | 微积分基础 — 极限·导数·积分 | 9 | 缩小 h 的减肥法 / 链式法则火车 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 助理 Haru | 偏导数与梯度 — 多个方向的斜率 | 8 | 雾中下山行动 / y 暂时冻结！ | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 助理 果蝇 | 优化 — 梯度下降与学习率 | 8 | 学习率 1.1 的过山车 / α = 0.0001 的蜗牛 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 博士 | 特征值·特征向量与 PCA — 找出数据的主轴 | 8 | 固执的箭头 / 被压扁的点云 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 总复习 — 公式图鉴与实战示例 | 11 | X 三人组的公式拉锯 / ReLU 门卫 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru（导览） | 目录 · 图鉴检索 · 先看哪里 | 125 | — | — |
| — | `practice/index.html` | 四 | 最后一章 · 实战练习场（`#shop` `#clinic` `#train` `#compress`，共12个任务） | — | — | — |

## 文件夹
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

重新生成：`python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
检查：`python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 版权
原始资料为研究所数学笔记信息图（MATH-01~15）。角色名称、设定和插图未经版权所有者安尚善的许可不得使用。数字示例仅供说明，不作为医疗、经营或投资判断的依据。

---

<a id="ja"></a>

# 数理図鑑 — AIのための数理的基礎

Ein Lexikon, in dem man die Mathematik nachschlagen kann, die in der KI verwendet wird — **fünfzehn Kapitel, 125 Einträge**. Es beruht auf der gesamten Laborquellnotiz **MATH-01 bis MATH-15**, und in jedem Kapitel führt das Laborteam (Dr., Haru, Fruchtfliege, Abacus, Sia, Moa, X1, X2, X3) reihum. Aufbau und Schwierigkeitsgrad orientieren sich am Schwesterprojekt [Erster Schritt zu Koordinaten](https://adminmrobo.github.io/hello_space_lab/index.html) und sind so geschrieben, dass man mit Mathematik aus der ersten Klasse der Oberstufe beginnen kann.

- Website: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html
- Text · Ahn Sangsun (Geschäftsführer der M-Robo GmbH) · [Über die Autorin bzw. den Autor](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Wenn Sie die Grundlagen zuerst als Geschichte sehen möchten: [Mathematik für KI — Mit Zahlen festhalten, in einem Zug lösen](https://adminmrobo.github.io/math_for_ai_lab/) (im Inhalt von Assistentin Haru empfohlen)

## Sprache

Diese Reihe ist im koreanischen Original und in sechs Fremdsprachfassungen verfügbar.

- Auswahl: Im Sprachauswahlfeld oben im Menü oder im 🌐-Banner unten rechts wählen. Die gewählte Sprache wird im Browser gespeichert.
- Automatischer Wechsel: Wer die koreanische Seite zum ersten Mal aufruft und dessen Browsersprache unterstützt wird, wird in die Sprachfassung umgeleitet. Wer über eine Übersetzungsadresse kommt, bleibt dort.
- Mit `?lang=en` am Ende der Adresse öffnet sich die Seite direkt in dieser Sprache.
- Dateien der Sprachfassungen haben das Muster `Name.Sprachcode.html`.

<!-- i18n:langtable -->
| Sprache | Dateiname | Direkt ansehen |
|---|---|---|
| 한국어 | `index.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Was in jedem Kapitel steckt
1. Die Situationsfrage der führenden Figur und „Für Neulinge — 3 Zeilen“
2. **Lexikoneinträge** — alle Kästen der Quellfolien ohne Auslassung: zuerst mit Worten · einmal mit Zahlen durchrechnen · aus Sicht der Schulmathematik · in der KI · (einklappbare) Formel
3. **Zwei lächelnde Bilder** (16-Bit-Pixelstil, derzeit Platzhalterbilder — `docs/IMAGE_PROMPTS.md`)
4. **Experimentierlabor** — ein Rechner oder Diagramm zum direkten Bewegen, warum diese Methode / Harus Formelkasten, Dr.s Lehrsatz
5. **KI-Urteilsecke** — Fehlerfindung in den voreiligen Antworten von Abacus, Kontrollquiz
6. **Colab-Übungsraum** — ① Übungs-Prompt für generative KI (zum Kopieren) ② tatsächlich lauffähiger Code (in Colab öffnen, .py/.ipynb) ③ Ausgabe ④ Vergleichsauftrag
7. Zusammenfassung · Begriffskarten · Abweichungen von der Quelle · Grenzen · Wissensindex (#kg) · Ontologie-Paket (#export)

## Fünfzehn Kapitel
| Quelle | ファイル | Führung | Titel | Einträge | Lächelnde Bilder | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Dr. | Grundlagen der Mathematik — Variablen, Terme, Funktionen | 8 | Der Kleiderschrank der Variablen, der Eigensinn der Konstanten / Ein kaputter Automat ist keine Funktion | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Haru | Grundlagen der linearen Algebra — Skalare, Vektoren, Matrizen | 9 | Das transponierte X2 / Die Einheitsmatrix ist ein Spiegel | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruchtfliege | Vektoroperationen — Addition, inneres Produkt, Länge, Winkel | 8 | Der Kälte-Krieg bei 90° / Der Wettbewerb um die Länge | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Abacus | Matrixoperationen — Multiplikation, Transposition, Inverse | 8 | Das AB ≠ BA-Durcheinander / Der Fluch der Determinante 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Lineare Gleichungssysteme — Ax = b und lineare Regression | 7 | Die einseitige Liebe der Parallelen / Zwillingsgleichungen | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Grundlagen der Wahrscheinlichkeit — Ereignisse, Addition, Multiplikation | 8 | Dreimal hintereinander ungerade / Die zweimal gezählte 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Bedingte Wahrscheinlichkeit und Bayes — Überzeugungen, die sich mit neuer Information ändern | 8 | Der Verrat des 99-%-Tests / Eine Überzeugung, die von Belegen lebt | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Grundlagen der Statistik — Mittelwert, Varianz, Quartile | 8 | Die 100 Punkte, die den Schnitt verzerren / Gleicher Schnitt, gegensätzliche Stimmung in der Klasse | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Wahrscheinlichkeitsverteilungen — Binomial, Poisson, Normal | 9 | Die Poisson-Prophezeiung des Callcenters / Die glockenförmige Warteschlange | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Korrelation und Kovarianz — wie stark Größen gemeinsam schwanken | 8 | Eiscreme und Haie / Die Falle von r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Abacus | Grundlagen der Analysis — Grenzwert, Ableitung, Integral | 9 | Diät mit kleiner werdendem h / Die Kettenregel als Zug | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Haru | Partielle Ableitungen und Gradient — Steigungen in mehreren Richtungen | 8 | Der Abstieg im Nebel / y friert kurz ein! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruchtfliege | Optimierung — Gradientenabstieg und Lernrate | 8 | Die Achterbahn bei Lernrate 1,1 / Die Schnecke bei α = 0,0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Dr. | Eigenwerte, Eigenvektoren und PCA — die Hauptachsen der Daten finden | 8 | Der eigensinnige Pfeil / Die plattgedrückte Punktwolke | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Gesamtübersicht — Formelreferenz und praktische Beispiele | 11 | Das Seilziehen der X-Trio-Formeln / Der ReLU-Türsteher | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (Wegweiser) | Inhalt · Lexikonsuche · Zuerst hier lesen | 125 | — | — |
| — | `practice/index.html` | Sechs | 最終章 · 実践練習場（`#shop` `#clinic` `#train` `#compress`、ミッション12個） | — | — | — |

## フォルダ
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

作り直し: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
検査: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 著作権
原資料は研究所の数学ノートのインフォグラフィック（MATH-01〜15）です。キャラクターの名前・設定・絵は著作権者のアン・サンソン（Ahn Sangsun）の許可なく使用できません。数値例は説明用であり、医療・経営・投資の判断の根拠ではありません。

---

<a id="uz"></a>

# Matematik lugʻat — Sun'iy intellekt uchun matematik asoslar

Sun'iy intellektda ishlatiladigan matematikani **oʻn besh bob, 125 ta modda**da qidirib koʻradigan lugʻat. Tadqiqot laboratoriyasining matematik daftar infografikasi **MATH-01 ~ MATH-15** toʻliq asos qilingan; har bobda tadqiqot xodimlari (Doktor, Haru, pashsha, AbaBot, Sena, Moa, X1, X2, X3) navbatma-navbat tushuntiradi. Tuzilishi va darajasi qoʻshni [Koordinatalar birinchi qadami](https://adminmrobo.github.io/hello_space_lab/index.html) seriyasidan namuna olingan, 9-sinf algebra bilan boshlash mumkin qilib yozilgan.

- Sayt: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Asosiy mazmunni avval hikoya shaklida koʻrish uchun: [Sun'iy intellekt uchun matematika — soʻzlar bilan jamlab, bir zarbda yechish](https://adminmrobo.github.io/math_for_ai_lab/) (mundarijada Yordamchi Haru tavsiya qiladi)

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nashrda koʻriladi.

- Tanlash: sahifa yuqori menyusidagi 🌐 til tanlash ro'yxati yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Hoziroq ko‘rish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Har bobda nimalar bor
1. Yoʻriqnoma xodimining vaziyat savoli va «Birinchi marta kelganlarga — 3 qator»
2. **Lugʻat moddalari** — asl slaydlardagi hech bir qutini tashlamasdan: avval soʻz bilan · sonda bir marta sinab koʻring · maktab matematikasi bilan · AIda · (yigʻiladigan) formula
3. **Kulgili rasm 2 ta** (16 bitli piksel uslubi, hozircha vaqtinchalik rasm — `docs/IMAGE_PROMPTS.md`)
4. **Tajriba stendi** — oʻzingiz harakatlantiradigan hisoblagich yoki grafik 1 ta, nega bu usul / Haruning formula qutisi, Doktorning teoremasi
5. **AI hukm burchagi** — AbaBotning shoshqaloq javobidagi xatoni topish, tekshiruv savollari
6. **Colab mashgʻulot xonasi** — ① generativ AI uchun mashq soʻrovi (nusxalash) ② amaldagi kod (Colabda ochish, .py/.ipynb) ③ bajarish natijasi ④ solishtirish vazifasi
7. Xulosa · tushunchalar kartochkasi · asl nusxadan farq · cheklov · bilimlar indeksi (#kg) · ontologiya toʻplami (#export)

## Oʻn besh bob
| Asl nusxa | Fayllar | Yoʻriqnoma | Sarlavha | Moddalar | Kulgili rasm | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doktor | Matematik asoslar — oʻzgaruvchi, ifoda, funksiya | 8 | Oʻzgaruvchilar javonchasi va doimiylarning qaysarligi / Buzilgan avtomat funksiya emas | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Yordamchi Haru | Chiziqli algebra asoslari — skalyar, vektor, matritsa | 9 | Transpozitsiya qilingan X2 / Birlik matritsa — ko'zgu | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Yordamchi pashsha | Vektor amallari — qoʻshish, ichki koʻpaytma, uzunlik, burchak | 8 | 90° burchakdagi sovuq urush / Uzunlik tanlovi | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matritsa amallari — koʻpaytma, transpozitsiya, teskari matritsa | 8 | AB ≠ BA janjali / Determinant 0 la'nati | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sena | Chiziqli tenglamalar sistemasi — Ax = b va chiziqli regressiya | 7 | Parallel chiziqlarning yashirin muhabbati / Egizak tenglamalar | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Ehtimollik asoslari — hodisa, qoʻshish, koʻpaytma | 8 | Uch marta ketma-ket toq hodisa / Ikki marta sanalgan 2-raqam | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Shartli ehtimollik va Bayes — yangi maʼlumot bilan tuzatiladigan ishonch | 8 | 99% tekshiruvning xiyonati / Dalil bilan oʻsadigan ishonch | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistika asoslari — oʻrtacha, dispersiya, kvartil | 8 | Oʻrtachani tortib ketgan 100 ball / Oʻrtacha bir xil, sinf ruhi aksincha | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Ehtimollik taqsimotlari — binomial, Puasson, normal | 9 | Call-markazning Puasson bashorati / Qoʻngʻiroq shaklidagi navbat | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sena | Korrelyatsiya va kovariatsiya — birgalikda oʻzgarish darajasi | 8 | Muz krem va akula / r = 0 tuzogʻi | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Differensial hisob asoslari — limit, hosila, integral | 9 | h ni kamaytirish diyeti / Zanjir qoidasi poyezdi | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Yordamchi Haru | Xususiy hosila va gradient — bir necha yoʻnalishdagi qiyalik | 8 | Tuman ichida pastga tushish / y bir zumga muz! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Yordamchi pashsha | Optimallashtirish — gradient tushishi va oʻrganish tezligi | 8 | Oʻrganish tezligi 1.1 bilan rollercoaster / α = 0.0001 salyangoz | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doktor | Xos qiymatlar, xos vektorlar va PCA — maʼlumotning asosiy oʻqini topish | 8 | Qaysar strelka / Yassilashgan nuqtalar buluti | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Umumiy takror — formulalar lugʻati va amaliy misollar | 11 | X uchligining formula tortishuvi / ReLU darvozabon | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (yoʻl boshlovchi) | Mundarija · lugʻatdan qidirish · avval qarash joylari | 125 | — | — |
| — | `practice/index.html` | toʻrt | Oxirgi bob · Amaliy mashq zali (`#shop` `#clinic` `#train` `#compress`, 12 ta topshiriq) | — | — | — |

## Papka
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Qayta yaratish: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Tekshiruv: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Mualliflik huquqi
Manba ma'lumotlari — tadqiqot laboratoriyasining matematik eslatma infografikasi (MATH-01~15). Personajlar nomi, sozlamalari va rasmlari huquq egasi Ahn Sangsun ruxsatisiz ishlatilishi mumkin emas. Raqamli misollar tushuntirish uchun berilgan va tibbiy, tijorat yoki investitsiya qarorlari uchun asos bo'lmaydi.

---

<a id="ru"></a>

# Каталог математики — математическая основа искусственного интеллекта

Справочник математики, которая используется в ИИ: **пятнадцать глав, 125 статей**. Основан на **MATH-01 ~ MATH-15** — всех инфографиках математического конспекта лаборатории. В каждой главе сотрудники (Доктор, Хару, Дрозофила, АбаБот, Сия, Моа, X1, X2, X3) ведут по очереди. Структура и уровень сложности взяты с сестринской серии [«Координаты: первый шаг»](https://adminmrobo.github.io/hello_space_lab/index.html), написано так, чтобы можно было начать с курса алгебры 9 класса.

- Сайт: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html
- Текст · Ан Сангсун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Чтобы сначала увидеть базу в виде истории: [Математика для ИИ — сохраняем числа и решаем за один раз](https://adminmrobo.github.io/math_for_ai_lab/) (в содержании рекомендует ассистент Хару)

## Язык

Эта серия доступна на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Что есть в каждой главе
1. Вопрос ведущего из ситуации и «Для тех, кто впервые — 3 строки»
2. **Статьи справочника** — все блоки исходного слайда без пропусков: сначала словами · один раз числами · школьная математика · ИИ · (свёрнутые) формулы
3. **Две смешные картинки** (пиксель-арт 16 бит; пока временные — `docs/IMAGE_PROMPTS.md`)
4. **Лаборатория** — калькулятор или график, который двигается; зачем этот метод / формула Хару; вывод Доктора
5. **Угол «Суждение ИИ»** — ищем ошибку в поспешном ответе АбаБота, квиз для проверки
6. **Комната Colab** — ① промпт для генеративного ИИ (копировать) ② реализованный код (открыть в Colab, .py/.ipynb) ③ результат запуска ④ задание на сравнение
7. Итоги · карточки терминов · где написано иначе, чем в исходнике · ограничения · указатель знаний (#kg) · пакет онтологии (#export)

## пятнадцать глав
| исходник | Файлы | ведущий | название | статьи | смешные картинки | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Доцент | Основы математики — переменные, выражения, функции | 8 | Шкаф переменных и упрямство констант / Сломанный автомат не функция | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Ассистент Хару | Основы линейной алгебры — скаляры, векторы, матрицы | 9 | X2, которую транспонировали / Единичная матрица — зеркало | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Исследователь-дрозофила | Векторные операции — сложение, скалярное произведение, длина, угол | 8 | Холодная война на угле 90° / Соревнование по длине | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | АбаБот | Матричные операции — умножение, транспонирование, обратная матрица | 8 | Скандал из-за AB ≠ BA / Проклятие нулевого определителя | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Сия | Системы линейных уравнений — Ax = b и линейная регрессия | 7 | Безнадёжная любовь параллельных прямых / Близнецы-уравнения | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Основы вероятности — события, сложение, умножение | 8 | Три нечётных подряд / Считали дважды — двойка | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Моа | Условная вероятность и Байес — убеждения, которые меняют новые сведения | 8 | Предательство теста 99% / Вера, которая растёт на доказательствах | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Основы статистики — среднее, дисперсия, квартили | 8 | Средний балл тянут 100 баллов / среднее одинаковое, а настроение в классе совершенно противоположное | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Распределения вероятностей — биномиальное, Пуассона, нормальное | 9 | Предсказание колл-центра по Пуассону / Очередь в колокольчатой форме | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Сия | Корреляция и ковариация — степень совместного движения | 8 | Мороженое и акулы / Ловушка r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | АбаБот | Основы анализа — предел, производная, интеграл | 9 | Диета с уменьшением h / Поезд цепного правила | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Ассистент Хару | Частные производные и градиент — наклоны по нескольким направлениям | 8 | Операция «спуск в тумане» / y на время замерзает! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Исследователь-дрозофила | Оптимизация — градиентный спуск и скорость обучения | 8 | Американские горки при скорости 1.1 / Улитка при α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Доцент | Собственные значения, собственные векторы и PCA — поиск главных осей данных | 8 | Упрямая стрелка / Сплющенное облако точек | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Итоги — справочник формул и практические примеры | 11 | Спор о формулах трёх X / Привратник ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Хару (путеводитель) | Содержание · поиск по справочнику · с чего начать | 125 | — | — |
| — | `practice/index.html` | шесть | Последняя глава · Практический полигон (`#shop` `#clinic` `#train` `#compress`, 12 миссий) | — | — | — |

## Папки
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Пересборка: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Проверка: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Авторское право
Исходные данные — инфографика математических заметок лаборатории (MATH-01~15). Имена персонажей, настройки и изображения не могут использоваться без разрешения правообладателя Ahn Sangsun. Числовые примеры приведены для пояснения и не являются основанием для медицинских, управленческих или инвестиционных решений.

---

<a id="vi"></a>

# Sổ tay toán — Nền tảng toán học cho trí tuệ nhân tạo

Đây là từ điển để tra cứu **mười lăm chương, 125 mục** toán học dùng trong trí tuệ nhân tạo. Dựa trên toàn bộ infographic sổ tay toán của phòng nghiên cứu **MATH-01 ~ MATH-15**, mỗi chương được các thành viên phòng nghiên cứu (tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·X1·X2·X3) thay nhau hướng dẫn. Cấu trúc và độ khó lấy [Bước đi đầu tiên với tọa độ](https://adminmrobo.github.io/hello_space_lab/index.html) làm mẫu, được viết để bắt đầu từ toán lớp 10.

- Trang: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html
- Văn bản · An Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Nếu muốn xem nội dung nền tảng dưới dạng câu chuyện trước: [Toán cho trí tuệ nhân tạo — gói dữ liệu, giải một lần](https://adminmrobo.github.io/math_for_ai_lab/) (trợ lý Haru đã giới thiệu trong mục lục)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì có trong mỗi chương
1. Câu hỏi tình huống của người hướng dẫn và "Gửi người mới — 3 dòng"
2. **Mục từ điển** — không bỏ sót hộp nào trong slide gốc: bằng lời trước · thử bằng số một lần · nhìn bằng toán phổ thông · trong AI · công thức (gấp lại)
3. **Hai tranh vui** (phong cách pixel 16-bit, hiện là tranh tạm — `docs/IMAGE_PROMPTS.md`)
4. **Phòng thí nghiệm** — một máy tính·đồ thị tương tác, tại sao phương pháp này / hộp công thức của Haru, định lý của tiến sĩ
5. **Góc phán đoán AI** — tìm chỗ sai trong câu trả lời vội vàng của AbaBot, quiz kiểm tra
6. **Phòng thực hành Colab** — ① prompt thực hành AI tạo sinh (sao chép) ② mã triển khai thực tế (mở trên Colab, .py/.ipynb) ③ kết quả chạy ④ bài tập so sánh
7. Tóm tắt · thẻ thuật ngữ · chỗ viết khác bản gốc · giới hạn · chỉ mục tri thức (#kg)·gói ontology (#export)

## Mười lăm chương
| Bản gốc | Tệp | Hướng dẫn | Tiêu đề | Mục | Tranh vui | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Tiến sĩ | Nền tảng toán — biến·biểu thức·hàm | 8 | Tủ quần áo của biến, sự cố chấp của hằng / Máy bán hàng hỏng không phải là hàm | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Trợ lý Haru | Nền tảng đại số tuyến tính — vô hướng·vector·ma trận | 9 | X2 bị chuyển vị / ma trận đơn vị là cái gương | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Trợ lý Ruồi giấm | Phép toán vector — cộng·tích vô hướng·độ dài·góc | 8 | Chiến tranh lạnh ở góc 90° / cuộc thi khoe độ dài | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Trợ lý AbaBot | Phép toán ma trận — nhân·chuyển vị·nghịch đảo | 8 | Vụ AB ≠ BA / lời nguyền định thức 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Hệ phương trình tuyến tính — Ax = b và hồi quy tuyến tính | 7 | Tình yêu đơn phương của hai đường song song / hai phương trình sinh đôi | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Nền tảng xác suất — biến cố·cộng·nhân | 8 | Biến cố lẻ ba lần liên tiếp / đếm hai lần mặt 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Xác suất có điều kiện và Bayes — niềm tin được sửa bởi thông tin mới | 8 | Phản bội của xét nghiệm 99% / niềm tin lớn lên nhờ bằng chứng | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Nền tảng thống kê — trung bình·phương sai·tứ phân vị | 8 | Điểm 100 kéo trung bình lên / trung bình bằng nhau mà không khí lớp hoàn toàn ngược | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Phân phối xác suất — nhị thức·Poisson·chuẩn | 9 | Dự báo Poisson của tổng đài / hàng xếp theo hình chuông | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Tương quan và hiệp phương sai — mức độ cùng biến thiên | 8 | Kem và cá mập / cái bẫy của r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Trợ lý AbaBot | Nền tảng vi tích phân — giới hạn·đạo hàm·tích phân | 9 | Ăn kiêng bằng cách giảm h / đoàn tàu quy tắc dây chuyền | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Trợ lý Haru | Đạo hàm riêng và gradient — độ dốc theo nhiều hướng | 8 | Chiến dịch xuống núi trong sương mù / y đóng băng tạm thời! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Trợ lý Ruồi giấm | Tối ưu — hạ gradient và tốc độ học | 8 | Tàu lượn của tốc độ học 1.1 / con sên của α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Tiến sĩ | Trị riêng·vector riêng và PCA — tìm trục chính của dữ liệu | 8 | Mũi tên cố chấp / đám mây điểm bị dẹt | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Tổng kết — bảng công thức và ví dụ thực hành | 11 | Cuộc giằng co công thức của bộ ba X / cửa ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (hướng dẫn) | Mục lục · tra cứu từ điển · nên xem trước | 125 | — | — |
| — | `practice/index.html` | Bốn | Trang cuối · Phòng luyện tập thực hành (`#shop` `#clinic` `#train` `#compress`, 12 nhiệm vụ) | — | — | — |

## Thư mục
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Dựng lại: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Kiểm tra: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Bản quyền
Dữ liệu gốc là infographic ghi chú toán của Viện nghiên cứu (MATH-01~15). Tên nhân vật, thiết lập và hình vẽ thuộc bản quyền của tác giả Ahn Sangsun, không được sử dụng khi chưa có sự cho phép. Các ví dụ số chỉ nhằm mục đích giải thích và không phải là căn cứ cho quyết định y tế, kinh doanh hay đầu tư.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Matematik lugʻat — Sun'iy intellekt uchun matematik asoslar

Sun'iy intellektda ishlatiladigan matematikani **oʻn besh bob, 125 ta modda**da qidirib koʻradigan lugʻat. Tadqiqot laboratoriyasining matematik daftar infografikasi **MATH-01 ~ MATH-15** toʻliq asos qilingan; har bobda tadqiqot xodimlari (Doktor, Haru, pashsha, AbaBot, Sena, Moa, X1, X2, X3) navbatma-navbat tushuntiradi. Tuzilishi va darajasi qoʻshni [Koordinatalar birinchi qadami](https://adminmrobo.github.io/hello_space_lab/index.html) seriyasidan namuna olingan, 9-sinf algebra bilan boshlash mumkin qilib yozilgan.

- Sayt: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Asosiy mazmunni avval hikoya shaklida koʻrish uchun: [Sun'iy intellekt uchun matematika — soʻzlar bilan jamlab, bir zarbda yechish](https://adminmrobo.github.io/math_for_ai_lab/) (mundarijada Yordamchi Haru tavsiya qiladi)

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nashrda koʻriladi.

- Tanlash: sahifa yuqori menyusidagi 🌐 til tanlash ro'yxati yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Hoziroq ko‘rish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Har bobda nimalar bor
1. Yoʻriqnoma xodimining vaziyat savoli va «Birinchi marta kelganlarga — 3 qator»
2. **Lugʻat moddalari** — asl slaydlardagi hech bir qutini tashlamasdan: avval soʻz bilan · sonda bir marta sinab koʻring · maktab matematikasi bilan · AIda · (yigʻiladigan) formula
3. **Kulgili rasm 2 ta** (16 bitli piksel uslubi, hozircha vaqtinchalik rasm — `docs/IMAGE_PROMPTS.md`)
4. **Tajriba stendi** — oʻzingiz harakatlantiradigan hisoblagich yoki grafik 1 ta, nega bu usul / Haruning formula qutisi, Doktorning teoremasi
5. **AI hukm burchagi** — AbaBotning shoshqaloq javobidagi xatoni topish, tekshiruv savollari
6. **Colab mashgʻulot xonasi** — ① generativ AI uchun mashq soʻrovi (nusxalash) ② amaldagi kod (Colabda ochish, .py/.ipynb) ③ bajarish natijasi ④ solishtirish vazifasi
7. Xulosa · tushunchalar kartochkasi · asl nusxadan farq · cheklov · bilimlar indeksi (#kg) · ontologiya toʻplami (#export)

## Oʻn besh bob
| Asl nusxa | Fayllar | Yoʻriqnoma | Sarlavha | Moddalar | Kulgili rasm | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doktor | Matematik asoslar — oʻzgaruvchi, ifoda, funksiya | 8 | Oʻzgaruvchilar javonchasi va doimiylarning qaysarligi / Buzilgan avtomat funksiya emas | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Yordamchi Haru | Chiziqli algebra asoslari — skalyar, vektor, matritsa | 9 | Transpozitsiya qilingan X2 / Birlik matritsa — ko'zgu | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Yordamchi pashsha | Vektor amallari — qoʻshish, ichki koʻpaytma, uzunlik, burchak | 8 | 90° burchakdagi sovuq urush / Uzunlik tanlovi | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matritsa amallari — koʻpaytma, transpozitsiya, teskari matritsa | 8 | AB ≠ BA janjali / Determinant 0 la'nati | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sena | Chiziqli tenglamalar sistemasi — Ax = b va chiziqli regressiya | 7 | Parallel chiziqlarning yashirin muhabbati / Egizak tenglamalar | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Ehtimollik asoslari — hodisa, qoʻshish, koʻpaytma | 8 | Uch marta ketma-ket toq hodisa / Ikki marta sanalgan 2-raqam | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Shartli ehtimollik va Bayes — yangi maʼlumot bilan tuzatiladigan ishonch | 8 | 99% tekshiruvning xiyonati / Dalil bilan oʻsadigan ishonch | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistika asoslari — oʻrtacha, dispersiya, kvartil | 8 | Oʻrtachani tortib ketgan 100 ball / Oʻrtacha bir xil, sinf ruhi aksincha | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Ehtimollik taqsimotlari — binomial, Puasson, normal | 9 | Call-markazning Puasson bashorati / Qoʻngʻiroq shaklidagi navbat | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sena | Korrelyatsiya va kovariatsiya — birgalikda oʻzgarish darajasi | 8 | Muz krem va akula / r = 0 tuzogʻi | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Differensial hisob asoslari — limit, hosila, integral | 9 | h ni kamaytirish diyeti / Zanjir qoidasi poyezdi | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Yordamchi Haru | Xususiy hosila va gradient — bir necha yoʻnalishdagi qiyalik | 8 | Tuman ichida pastga tushish / y bir zumga muz! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Yordamchi pashsha | Optimallashtirish — gradient tushishi va oʻrganish tezligi | 8 | Oʻrganish tezligi 1.1 bilan rollercoaster / α = 0.0001 salyangoz | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doktor | Xos qiymatlar, xos vektorlar va PCA — maʼlumotning asosiy oʻqini topish | 8 | Qaysar strelka / Yassilashgan nuqtalar buluti | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Umumiy takror — formulalar lugʻati va amaliy misollar | 11 | X uchligining formula tortishuvi / ReLU darvozabon | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (yoʻl boshlovchi) | Mundarija · lugʻatdan qidirish · avval qarash joylari | 125 | — | — |
| — | `practice/index.html` | toʻrt | Oxirgi bob · Amaliy mashq zali (`#shop` `#clinic` `#train` `#compress`, 12 ta topshiriq) | — | — | — |

## Papka
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Qayta yaratish: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Tekshiruv: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Mualliflik huquqi
Manba ma'lumotlari — tadqiqot laboratoriyasining matematik eslatma infografikasi (MATH-01~15). Personajlar nomi, sozlamalari va rasmlari huquq egasi Ahn Sangsun ruxsatisiz ishlatilishi mumkin emas. Raqamli misollar tushuntirish uchun berilgan va tibbiy, tijorat yoki investitsiya qarorlari uchun asos bo'lmaydi.

---

<a id="en"></a>

# Math Guide for AI — The mathematical foundations for artificial intelligence

A reference book for the math used in AI, with **fifteen chapters and 125 entries**. Built on the lab's math-notes infographics **MATH-01 to MATH-15** in full, each chapter is guided in turn by a lab member (Dr., Haru, Fruit Fly, AbaBot, Sia, Moa, X1, X2, X3). Its structure and difficulty follow the sister series [First Steps in Coordinates](https://adminmrobo.github.io/hello_space_lab/index.html), written so that Grade 10 school math is enough to start.

- Site: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- To see the basics as a story first: [Mathematics for AI — Pack Data into Numbers, Solve It in One Go](https://adminmrobo.github.io/math_for_ai_lab/) (Haru recommends it from the contents page)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in your browser.
- Auto switch: when you first visit a Korean page, if your browser language is supported, you are moved to that language's version. If you arrive at a translated address, it opens as is.
- Add `?lang=en` (or a similar code) to the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## What each chapter contains
1. The guide's situational question and a "For first-time visitors — 3 lines" section
2. **Reference entries** — every box from the original slides: plain words first · one try with numbers · school math · how AI uses it · (folded) formula
3. **Two smiling pictures** (16-bit pixel style; temporary art for now — `docs/IMAGE_PROMPTS.md`)
4. **Lab** — one calculator or graph you move, why this method / Haru's formula box, Dr.'s theorem
5. **AI Judgment Corner** — find the mistakes in AbaBot's hasty answers, and take a quiz to check.
6. **Colab practice room** — ① generative-AI practice prompt (copy) ② working implementation code (open in Colab, .py/.ipynb) ③ run result ④ comparison exercise
7. Summary · glossary cards · where we wrote it differently from the original · limits · knowledge index (#kg) and ontology export (#export)

## Fifteen chapters
| Original | Files | Guide | Title | Entries | Smiling pictures | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doctor | Math basics — variables, expressions, functions | 8 | Variables in a wardrobe, constants with stubborn habits / A broken vending machine is not a function | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Assistant Haru | Linear algebra basics — scalars, vectors, matrices | 9 | X2 transposed / The identity matrix is a mirror | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruit Fly Researcher | Vector operations — addition, dot product, length, angle | 8 | The cold war at 90° / The length-bragging contest | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matrix operations — multiplication, transpose, inverse | 8 | The AB ≠ BA scandal / The curse of a zero determinant | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Linear systems — Ax = b and linear regression | 7 | A parallel line's one-sided love / Twin equations | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Probability basics — events, addition, multiplication | 8 | Three odd numbers in a row / Counting the 2 twice | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Conditional probability and Bayes — beliefs revised by new information | 8 | The betrayal of the 99% test / A belief that grows on evidence | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistics basics — mean, variance, quartiles | 8 | A 100 that dragged the average / Same average, opposite class mood | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Probability distributions — binomial, Poisson, normal | 9 | The Poisson forecast of a call center / Lining up in a bell curve | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Correlation and covariance — how much things move together | 8 | Ice cream and sharks / The trap of r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Calculus basics — limits, derivatives, integrals | 9 | A diet that shrinks h / The chain-rule train | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Assistant Haru | Partial derivatives and gradients — slopes in many directions | 8 | The downhill plan in fog / y freezes for a moment! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruit Fly Researcher | Optimization — gradient descent and learning rate | 8 | The rollercoaster of learning rate 1.1 / The snail of α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doctor | Eigenvalues, eigenvectors and PCA — finding the principal axes of data | 8 | The stubborn arrow / A flattened point cloud | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Summary — formula reference and worked examples | 11 | The tug-of-war between the three X's formulas / The ReLU gatekeeper | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (route guide) | Contents · reference search · where to start | 125 | — | — |
| — | `practice/index.html` | Four | Final chapter · Practice room (`#shop` `#clinic` `#train` `#compress`, 12 missions) | — | — | — |

## Folders
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Rebuild: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Checks: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Copyright
The source material is the lab's math notebook infographics (MATH-01 to 15). The character names, settings, and artwork belong to the copyright holder, Ahn Sangsun, and may not be used without permission. The numeric examples are for illustration only and are not a basis for medical, business, or investment decisions.

---

<a id="zh"></a>

# 数学图鉴 — 人工智能的数学基础

这是一本可以按词查阅的图鉴，收录了人工智能用到的数学，共**十五章、125 个条目**。以研究所数学笔记信息图 **MATH-01 ~ MATH-15** 全部为基础，每章由研究所成员（博士·Haru·果蝇·算盘宝·西娅·茉雅·X1·X2·X3）轮流讲解。结构与难度以姊妹篇 [坐标入门](https://adminmrobo.github.io/hello_space_lab/index.html) 为范本，写成高中一年级数学即可开始的样子。

- 网站：https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html
- 文 · 安相善（(株)M-Robo 代表）· [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 想先用故事了解基础内容：[人工智能的数学 — 用数字装下，一次求解](https://adminmrobo.github.io/math_for_ai_lab/)（在目录中由助理 Haru 推荐）

## 语言

本系列有韩语原文和六个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，就会切换到该语言版本。若以译本地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 每章包含的内容
1. 讲解角色的情境提问与「给初次来访者的 — 三行」
2. **图鉴条目** — 原始幻灯片的方框一个不落：用话说 · 用数字试一次 · 用中学数学看 · 在 AI 里怎么用 · （可折叠的）公式
3. **两幅微笑画**（16 位像素风，目前为临时画作 — `docs/IMAGE_PROMPTS.md`）
4. **实验室** — 一个可亲手拨动的计算器·图表，为什么是这个方法 / Haru 的公式框，博士的定理
5. **AI 判断角** — 从算盘宝草率的答案中找出错误，确认小测验
6. **Colab 实习室** — ① 生成式 AI 实习提示词（可复制）② 实际实现代码（在 Colab 中打开，.py/.ipynb）③ 运行结果 ④ 对比作业
7. 总结 · 术语卡片 · 与原始资料不同之处 · 局限 · 知识索引（#kg）·本体论打包（#export）

## 十五章
| 原始资料 | 文件 | 导览 | 标题 | 条目 | 微笑画 | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 博士 | 数学基础 — 变量·式·函数 | 8 | 变量的衣柜，常数的固执 / 坏掉的自动售货机不是函数 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 助理 Haru | 线性代数基础 — 标量·向量·矩阵 | 9 | 被转置的 X2 / 单位矩阵是镜子 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 助理 果蝇 | 向量运算 — 加法·内积·长度·夹角 | 8 | 夹角 90° 的冷战 / 长度大赛 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 助理 算盘宝 | 矩阵运算 — 乘法·转置·逆矩阵 | 8 | AB ≠ BA 风波 / 行列式为 0 的诅咒 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 西娅 | 线性方程组 — Ax = b 与线性回归 | 7 | 平行线的单相思 / 双胞胎方程 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 概率基础 — 事件·加法·乘法 | 8 | 连续三次奇数的事件 / 数了两次的 2 点 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 茉雅 | 条件概率与贝叶斯 — 用新信息修正信念 | 8 | 99% 检验的背叛 / 靠证据成长的信念 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 统计基础 — 平均·方差·四分位 | 8 | 被 100 分拉高的平均 / 平均相同，班级气氛却截然相反 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 概率分布 — 二项·泊松·正态 | 9 | 呼叫中心的泊松预言 / 钟形排队 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 西娅 | 相关与协方差 — 一起变动的程度 | 8 | 冰淇淋与鲨鱼 / r = 0 的陷阱 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 助理 算盘宝 | 微积分基础 — 极限·导数·积分 | 9 | 缩小 h 的减肥法 / 链式法则火车 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 助理 Haru | 偏导数与梯度 — 多个方向的斜率 | 8 | 雾中下山行动 / y 暂时冻结！ | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 助理 果蝇 | 优化 — 梯度下降与学习率 | 8 | 学习率 1.1 的过山车 / α = 0.0001 的蜗牛 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 博士 | 特征值·特征向量与 PCA — 找出数据的主轴 | 8 | 固执的箭头 / 被压扁的点云 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 总复习 — 公式图鉴与实战示例 | 11 | X 三人组的公式拉锯 / ReLU 门卫 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru（导览） | 目录 · 图鉴检索 · 先看哪里 | 125 | — | — |
| — | `practice/index.html` | 四 | 最后一章 · 实战练习场（`#shop` `#clinic` `#train` `#compress`，共12个任务） | — | — | — |

## 文件夹
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

重新生成：`python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
检查：`python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 版权
原始资料为研究所数学笔记信息图（MATH-01~15）。角色名称、设定和插图未经版权所有者安尚善的许可不得使用。数字示例仅供说明，不作为医疗、经营或投资判断的依据。

---

<a id="ja"></a>

# 数理図鑑 — AIのための数理的基礎

Ein Lexikon, in dem man die Mathematik nachschlagen kann, die in der KI verwendet wird — **fünfzehn Kapitel, 125 Einträge**. Es beruht auf der gesamten Laborquellnotiz **MATH-01 bis MATH-15**, und in jedem Kapitel führt das Laborteam (Dr., Haru, Fruchtfliege, Abacus, Sia, Moa, X1, X2, X3) reihum. Aufbau und Schwierigkeitsgrad orientieren sich am Schwesterprojekt [Erster Schritt zu Koordinaten](https://adminmrobo.github.io/hello_space_lab/index.html) und sind so geschrieben, dass man mit Mathematik aus der ersten Klasse der Oberstufe beginnen kann.

- Website: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html
- Text · Ahn Sangsun (Geschäftsführer der M-Robo GmbH) · [Über die Autorin bzw. den Autor](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Wenn Sie die Grundlagen zuerst als Geschichte sehen möchten: [Mathematik für KI — Mit Zahlen festhalten, in einem Zug lösen](https://adminmrobo.github.io/math_for_ai_lab/) (im Inhalt von Assistentin Haru empfohlen)

## Sprache

Diese Reihe ist im koreanischen Original und in sechs Fremdsprachfassungen verfügbar.

- Auswahl: Im Sprachauswahlfeld oben im Menü oder im 🌐-Banner unten rechts wählen. Die gewählte Sprache wird im Browser gespeichert.
- Automatischer Wechsel: Wer die koreanische Seite zum ersten Mal aufruft und dessen Browsersprache unterstützt wird, wird in die Sprachfassung umgeleitet. Wer über eine Übersetzungsadresse kommt, bleibt dort.
- Mit `?lang=en` am Ende der Adresse öffnet sich die Seite direkt in dieser Sprache.
- Dateien der Sprachfassungen haben das Muster `Name.Sprachcode.html`.

<!-- i18n:langtable -->
| Sprache | Dateiname | Direkt ansehen |
|---|---|---|
| 한국어 | `index.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Was in jedem Kapitel steckt
1. Die Situationsfrage der führenden Figur und „Für Neulinge — 3 Zeilen“
2. **Lexikoneinträge** — alle Kästen der Quellfolien ohne Auslassung: zuerst mit Worten · einmal mit Zahlen durchrechnen · aus Sicht der Schulmathematik · in der KI · (einklappbare) Formel
3. **Zwei lächelnde Bilder** (16-Bit-Pixelstil, derzeit Platzhalterbilder — `docs/IMAGE_PROMPTS.md`)
4. **Experimentierlabor** — ein Rechner oder Diagramm zum direkten Bewegen, warum diese Methode / Harus Formelkasten, Dr.s Lehrsatz
5. **KI-Urteilsecke** — Fehlerfindung in den voreiligen Antworten von Abacus, Kontrollquiz
6. **Colab-Übungsraum** — ① Übungs-Prompt für generative KI (zum Kopieren) ② tatsächlich lauffähiger Code (in Colab öffnen, .py/.ipynb) ③ Ausgabe ④ Vergleichsauftrag
7. Zusammenfassung · Begriffskarten · Abweichungen von der Quelle · Grenzen · Wissensindex (#kg) · Ontologie-Paket (#export)

## Fünfzehn Kapitel
| Quelle | ファイル | Führung | Titel | Einträge | Lächelnde Bilder | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Dr. | Grundlagen der Mathematik — Variablen, Terme, Funktionen | 8 | Der Kleiderschrank der Variablen, der Eigensinn der Konstanten / Ein kaputter Automat ist keine Funktion | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Haru | Grundlagen der linearen Algebra — Skalare, Vektoren, Matrizen | 9 | Das transponierte X2 / Die Einheitsmatrix ist ein Spiegel | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruchtfliege | Vektoroperationen — Addition, inneres Produkt, Länge, Winkel | 8 | Der Kälte-Krieg bei 90° / Der Wettbewerb um die Länge | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Abacus | Matrixoperationen — Multiplikation, Transposition, Inverse | 8 | Das AB ≠ BA-Durcheinander / Der Fluch der Determinante 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Lineare Gleichungssysteme — Ax = b und lineare Regression | 7 | Die einseitige Liebe der Parallelen / Zwillingsgleichungen | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Grundlagen der Wahrscheinlichkeit — Ereignisse, Addition, Multiplikation | 8 | Dreimal hintereinander ungerade / Die zweimal gezählte 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Bedingte Wahrscheinlichkeit und Bayes — Überzeugungen, die sich mit neuer Information ändern | 8 | Der Verrat des 99-%-Tests / Eine Überzeugung, die von Belegen lebt | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Grundlagen der Statistik — Mittelwert, Varianz, Quartile | 8 | Die 100 Punkte, die den Schnitt verzerren / Gleicher Schnitt, gegensätzliche Stimmung in der Klasse | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Wahrscheinlichkeitsverteilungen — Binomial, Poisson, Normal | 9 | Die Poisson-Prophezeiung des Callcenters / Die glockenförmige Warteschlange | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Korrelation und Kovarianz — wie stark Größen gemeinsam schwanken | 8 | Eiscreme und Haie / Die Falle von r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Abacus | Grundlagen der Analysis — Grenzwert, Ableitung, Integral | 9 | Diät mit kleiner werdendem h / Die Kettenregel als Zug | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Haru | Partielle Ableitungen und Gradient — Steigungen in mehreren Richtungen | 8 | Der Abstieg im Nebel / y friert kurz ein! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruchtfliege | Optimierung — Gradientenabstieg und Lernrate | 8 | Die Achterbahn bei Lernrate 1,1 / Die Schnecke bei α = 0,0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Dr. | Eigenwerte, Eigenvektoren und PCA — die Hauptachsen der Daten finden | 8 | Der eigensinnige Pfeil / Die plattgedrückte Punktwolke | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Gesamtübersicht — Formelreferenz und praktische Beispiele | 11 | Das Seilziehen der X-Trio-Formeln / Der ReLU-Türsteher | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (Wegweiser) | Inhalt · Lexikonsuche · Zuerst hier lesen | 125 | — | — |
| — | `practice/index.html` | Sechs | 最終章 · 実践練習場（`#shop` `#clinic` `#train` `#compress`、ミッション12個） | — | — | — |

## フォルダ
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

作り直し: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
検査: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 著作権
原資料は研究所の数学ノートのインフォグラフィック（MATH-01〜15）です。キャラクターの名前・設定・絵は著作権者のアン・サンソン（Ahn Sangsun）の許可なく使用できません。数値例は説明用であり、医療・経営・投資の判断の根拠ではありません。

---

<a id="uz"></a>

# Matematik lugʻat — Sun'iy intellekt uchun matematik asoslar

Sun'iy intellektda ishlatiladigan matematikani **oʻn besh bob, 125 ta modda**da qidirib koʻradigan lugʻat. Tadqiqot laboratoriyasining matematik daftar infografikasi **MATH-01 ~ MATH-15** toʻliq asos qilingan; har bobda tadqiqot xodimlari (Doktor, Haru, pashsha, AbaBot, Sena, Moa, X1, X2, X3) navbatma-navbat tushuntiradi. Tuzilishi va darajasi qoʻshni [Koordinatalar birinchi qadami](https://adminmrobo.github.io/hello_space_lab/index.html) seriyasidan namuna olingan, 9-sinf algebra bilan boshlash mumkin qilib yozilgan.

- Sayt: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Asosiy mazmunni avval hikoya shaklida koʻrish uchun: [Sun'iy intellekt uchun matematika — soʻzlar bilan jamlab, bir zarbda yechish](https://adminmrobo.github.io/math_for_ai_lab/) (mundarijada Yordamchi Haru tavsiya qiladi)

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nashrda koʻriladi.

- Tanlash: sahifa yuqori menyusidagi 🌐 til tanlash ro'yxati yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Hoziroq ko‘rish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Har bobda nimalar bor
1. Yoʻriqnoma xodimining vaziyat savoli va «Birinchi marta kelganlarga — 3 qator»
2. **Lugʻat moddalari** — asl slaydlardagi hech bir qutini tashlamasdan: avval soʻz bilan · sonda bir marta sinab koʻring · maktab matematikasi bilan · AIda · (yigʻiladigan) formula
3. **Kulgili rasm 2 ta** (16 bitli piksel uslubi, hozircha vaqtinchalik rasm — `docs/IMAGE_PROMPTS.md`)
4. **Tajriba stendi** — oʻzingiz harakatlantiradigan hisoblagich yoki grafik 1 ta, nega bu usul / Haruning formula qutisi, Doktorning teoremasi
5. **AI hukm burchagi** — AbaBotning shoshqaloq javobidagi xatoni topish, tekshiruv savollari
6. **Colab mashgʻulot xonasi** — ① generativ AI uchun mashq soʻrovi (nusxalash) ② amaldagi kod (Colabda ochish, .py/.ipynb) ③ bajarish natijasi ④ solishtirish vazifasi
7. Xulosa · tushunchalar kartochkasi · asl nusxadan farq · cheklov · bilimlar indeksi (#kg) · ontologiya toʻplami (#export)

## Oʻn besh bob
| Asl nusxa | Fayllar | Yoʻriqnoma | Sarlavha | Moddalar | Kulgili rasm | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doktor | Matematik asoslar — oʻzgaruvchi, ifoda, funksiya | 8 | Oʻzgaruvchilar javonchasi va doimiylarning qaysarligi / Buzilgan avtomat funksiya emas | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Yordamchi Haru | Chiziqli algebra asoslari — skalyar, vektor, matritsa | 9 | Transpozitsiya qilingan X2 / Birlik matritsa — ko'zgu | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Yordamchi pashsha | Vektor amallari — qoʻshish, ichki koʻpaytma, uzunlik, burchak | 8 | 90° burchakdagi sovuq urush / Uzunlik tanlovi | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matritsa amallari — koʻpaytma, transpozitsiya, teskari matritsa | 8 | AB ≠ BA janjali / Determinant 0 la'nati | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sena | Chiziqli tenglamalar sistemasi — Ax = b va chiziqli regressiya | 7 | Parallel chiziqlarning yashirin muhabbati / Egizak tenglamalar | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Ehtimollik asoslari — hodisa, qoʻshish, koʻpaytma | 8 | Uch marta ketma-ket toq hodisa / Ikki marta sanalgan 2-raqam | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Shartli ehtimollik va Bayes — yangi maʼlumot bilan tuzatiladigan ishonch | 8 | 99% tekshiruvning xiyonati / Dalil bilan oʻsadigan ishonch | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistika asoslari — oʻrtacha, dispersiya, kvartil | 8 | Oʻrtachani tortib ketgan 100 ball / Oʻrtacha bir xil, sinf ruhi aksincha | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Ehtimollik taqsimotlari — binomial, Puasson, normal | 9 | Call-markazning Puasson bashorati / Qoʻngʻiroq shaklidagi navbat | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sena | Korrelyatsiya va kovariatsiya — birgalikda oʻzgarish darajasi | 8 | Muz krem va akula / r = 0 tuzogʻi | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Differensial hisob asoslari — limit, hosila, integral | 9 | h ni kamaytirish diyeti / Zanjir qoidasi poyezdi | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Yordamchi Haru | Xususiy hosila va gradient — bir necha yoʻnalishdagi qiyalik | 8 | Tuman ichida pastga tushish / y bir zumga muz! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Yordamchi pashsha | Optimallashtirish — gradient tushishi va oʻrganish tezligi | 8 | Oʻrganish tezligi 1.1 bilan rollercoaster / α = 0.0001 salyangoz | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doktor | Xos qiymatlar, xos vektorlar va PCA — maʼlumotning asosiy oʻqini topish | 8 | Qaysar strelka / Yassilashgan nuqtalar buluti | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Umumiy takror — formulalar lugʻati va amaliy misollar | 11 | X uchligining formula tortishuvi / ReLU darvozabon | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (yoʻl boshlovchi) | Mundarija · lugʻatdan qidirish · avval qarash joylari | 125 | — | — |
| — | `practice/index.html` | toʻrt | Oxirgi bob · Amaliy mashq zali (`#shop` `#clinic` `#train` `#compress`, 12 ta topshiriq) | — | — | — |

## Papka
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Qayta yaratish: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Tekshiruv: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Mualliflik huquqi
Manba ma'lumotlari — tadqiqot laboratoriyasining matematik eslatma infografikasi (MATH-01~15). Personajlar nomi, sozlamalari va rasmlari huquq egasi Ahn Sangsun ruxsatisiz ishlatilishi mumkin emas. Raqamli misollar tushuntirish uchun berilgan va tibbiy, tijorat yoki investitsiya qarorlari uchun asos bo'lmaydi.

---

<a id="ru"></a>

# Каталог математики — математическая основа искусственного интеллекта

Справочник математики, которая используется в ИИ: **пятнадцать глав, 125 статей**. Основан на **MATH-01 ~ MATH-15** — всех инфографиках математического конспекта лаборатории. В каждой главе сотрудники (Доктор, Хару, Дрозофила, АбаБот, Сия, Моа, X1, X2, X3) ведут по очереди. Структура и уровень сложности взяты с сестринской серии [«Координаты: первый шаг»](https://adminmrobo.github.io/hello_space_lab/index.html), написано так, чтобы можно было начать с курса алгебры 9 класса.

- Сайт: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html
- Текст · Ан Сангсун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Чтобы сначала увидеть базу в виде истории: [Математика для ИИ — сохраняем числа и решаем за один раз](https://adminmrobo.github.io/math_for_ai_lab/) (в содержании рекомендует ассистент Хару)

## Язык

Эта серия доступна на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Что есть в каждой главе
1. Вопрос ведущего из ситуации и «Для тех, кто впервые — 3 строки»
2. **Статьи справочника** — все блоки исходного слайда без пропусков: сначала словами · один раз числами · школьная математика · ИИ · (свёрнутые) формулы
3. **Две смешные картинки** (пиксель-арт 16 бит; пока временные — `docs/IMAGE_PROMPTS.md`)
4. **Лаборатория** — калькулятор или график, который двигается; зачем этот метод / формула Хару; вывод Доктора
5. **Угол «Суждение ИИ»** — ищем ошибку в поспешном ответе АбаБота, квиз для проверки
6. **Комната Colab** — ① промпт для генеративного ИИ (копировать) ② реализованный код (открыть в Colab, .py/.ipynb) ③ результат запуска ④ задание на сравнение
7. Итоги · карточки терминов · где написано иначе, чем в исходнике · ограничения · указатель знаний (#kg) · пакет онтологии (#export)

## пятнадцать глав
| исходник | Файлы | ведущий | название | статьи | смешные картинки | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Доцент | Основы математики — переменные, выражения, функции | 8 | Шкаф переменных и упрямство констант / Сломанный автомат не функция | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Ассистент Хару | Основы линейной алгебры — скаляры, векторы, матрицы | 9 | X2, которую транспонировали / Единичная матрица — зеркало | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Исследователь-дрозофила | Векторные операции — сложение, скалярное произведение, длина, угол | 8 | Холодная война на угле 90° / Соревнование по длине | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | АбаБот | Матричные операции — умножение, транспонирование, обратная матрица | 8 | Скандал из-за AB ≠ BA / Проклятие нулевого определителя | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Сия | Системы линейных уравнений — Ax = b и линейная регрессия | 7 | Безнадёжная любовь параллельных прямых / Близнецы-уравнения | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Основы вероятности — события, сложение, умножение | 8 | Три нечётных подряд / Считали дважды — двойка | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Моа | Условная вероятность и Байес — убеждения, которые меняют новые сведения | 8 | Предательство теста 99% / Вера, которая растёт на доказательствах | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Основы статистики — среднее, дисперсия, квартили | 8 | Средний балл тянут 100 баллов / среднее одинаковое, а настроение в классе совершенно противоположное | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Распределения вероятностей — биномиальное, Пуассона, нормальное | 9 | Предсказание колл-центра по Пуассону / Очередь в колокольчатой форме | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Сия | Корреляция и ковариация — степень совместного движения | 8 | Мороженое и акулы / Ловушка r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | АбаБот | Основы анализа — предел, производная, интеграл | 9 | Диета с уменьшением h / Поезд цепного правила | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Ассистент Хару | Частные производные и градиент — наклоны по нескольким направлениям | 8 | Операция «спуск в тумане» / y на время замерзает! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Исследователь-дрозофила | Оптимизация — градиентный спуск и скорость обучения | 8 | Американские горки при скорости 1.1 / Улитка при α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Доцент | Собственные значения, собственные векторы и PCA — поиск главных осей данных | 8 | Упрямая стрелка / Сплющенное облако точек | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Итоги — справочник формул и практические примеры | 11 | Спор о формулах трёх X / Привратник ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Хару (путеводитель) | Содержание · поиск по справочнику · с чего начать | 125 | — | — |
| — | `practice/index.html` | шесть | Последняя глава · Практический полигон (`#shop` `#clinic` `#train` `#compress`, 12 миссий) | — | — | — |

## Папки
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Пересборка: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Проверка: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Авторское право
Исходные данные — инфографика математических заметок лаборатории (MATH-01~15). Имена персонажей, настройки и изображения не могут использоваться без разрешения правообладателя Ahn Sangsun. Числовые примеры приведены для пояснения и не являются основанием для медицинских, управленческих или инвестиционных решений.

---

<a id="vi"></a>

# Sổ tay toán — Nền tảng toán học cho trí tuệ nhân tạo

Đây là từ điển để tra cứu **mười lăm chương, 125 mục** toán học dùng trong trí tuệ nhân tạo. Dựa trên toàn bộ infographic sổ tay toán của phòng nghiên cứu **MATH-01 ~ MATH-15**, mỗi chương được các thành viên phòng nghiên cứu (tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·X1·X2·X3) thay nhau hướng dẫn. Cấu trúc và độ khó lấy [Bước đi đầu tiên với tọa độ](https://adminmrobo.github.io/hello_space_lab/index.html) làm mẫu, được viết để bắt đầu từ toán lớp 10.

- Trang: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html
- Văn bản · An Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Nếu muốn xem nội dung nền tảng dưới dạng câu chuyện trước: [Toán cho trí tuệ nhân tạo — gói dữ liệu, giải một lần](https://adminmrobo.github.io/math_for_ai_lab/) (trợ lý Haru đã giới thiệu trong mục lục)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì có trong mỗi chương
1. Câu hỏi tình huống của người hướng dẫn và "Gửi người mới — 3 dòng"
2. **Mục từ điển** — không bỏ sót hộp nào trong slide gốc: bằng lời trước · thử bằng số một lần · nhìn bằng toán phổ thông · trong AI · công thức (gấp lại)
3. **Hai tranh vui** (phong cách pixel 16-bit, hiện là tranh tạm — `docs/IMAGE_PROMPTS.md`)
4. **Phòng thí nghiệm** — một máy tính·đồ thị tương tác, tại sao phương pháp này / hộp công thức của Haru, định lý của tiến sĩ
5. **Góc phán đoán AI** — tìm chỗ sai trong câu trả lời vội vàng của AbaBot, quiz kiểm tra
6. **Phòng thực hành Colab** — ① prompt thực hành AI tạo sinh (sao chép) ② mã triển khai thực tế (mở trên Colab, .py/.ipynb) ③ kết quả chạy ④ bài tập so sánh
7. Tóm tắt · thẻ thuật ngữ · chỗ viết khác bản gốc · giới hạn · chỉ mục tri thức (#kg)·gói ontology (#export)

## Mười lăm chương
| Bản gốc | Tệp | Hướng dẫn | Tiêu đề | Mục | Tranh vui | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Tiến sĩ | Nền tảng toán — biến·biểu thức·hàm | 8 | Tủ quần áo của biến, sự cố chấp của hằng / Máy bán hàng hỏng không phải là hàm | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Trợ lý Haru | Nền tảng đại số tuyến tính — vô hướng·vector·ma trận | 9 | X2 bị chuyển vị / ma trận đơn vị là cái gương | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Trợ lý Ruồi giấm | Phép toán vector — cộng·tích vô hướng·độ dài·góc | 8 | Chiến tranh lạnh ở góc 90° / cuộc thi khoe độ dài | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Trợ lý AbaBot | Phép toán ma trận — nhân·chuyển vị·nghịch đảo | 8 | Vụ AB ≠ BA / lời nguyền định thức 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Hệ phương trình tuyến tính — Ax = b và hồi quy tuyến tính | 7 | Tình yêu đơn phương của hai đường song song / hai phương trình sinh đôi | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Nền tảng xác suất — biến cố·cộng·nhân | 8 | Biến cố lẻ ba lần liên tiếp / đếm hai lần mặt 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Xác suất có điều kiện và Bayes — niềm tin được sửa bởi thông tin mới | 8 | Phản bội của xét nghiệm 99% / niềm tin lớn lên nhờ bằng chứng | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Nền tảng thống kê — trung bình·phương sai·tứ phân vị | 8 | Điểm 100 kéo trung bình lên / trung bình bằng nhau mà không khí lớp hoàn toàn ngược | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Phân phối xác suất — nhị thức·Poisson·chuẩn | 9 | Dự báo Poisson của tổng đài / hàng xếp theo hình chuông | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Tương quan và hiệp phương sai — mức độ cùng biến thiên | 8 | Kem và cá mập / cái bẫy của r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Trợ lý AbaBot | Nền tảng vi tích phân — giới hạn·đạo hàm·tích phân | 9 | Ăn kiêng bằng cách giảm h / đoàn tàu quy tắc dây chuyền | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Trợ lý Haru | Đạo hàm riêng và gradient — độ dốc theo nhiều hướng | 8 | Chiến dịch xuống núi trong sương mù / y đóng băng tạm thời! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Trợ lý Ruồi giấm | Tối ưu — hạ gradient và tốc độ học | 8 | Tàu lượn của tốc độ học 1.1 / con sên của α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Tiến sĩ | Trị riêng·vector riêng và PCA — tìm trục chính của dữ liệu | 8 | Mũi tên cố chấp / đám mây điểm bị dẹt | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Tổng kết — bảng công thức và ví dụ thực hành | 11 | Cuộc giằng co công thức của bộ ba X / cửa ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (hướng dẫn) | Mục lục · tra cứu từ điển · nên xem trước | 125 | — | — |
| — | `practice/index.html` | Bốn | Trang cuối · Phòng luyện tập thực hành (`#shop` `#clinic` `#train` `#compress`, 12 nhiệm vụ) | — | — | — |

## Thư mục
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Dựng lại: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Kiểm tra: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Bản quyền
Dữ liệu gốc là infographic ghi chú toán của Viện nghiên cứu (MATH-01~15). Tên nhân vật, thiết lập và hình vẽ thuộc bản quyền của tác giả Ahn Sangsun, không được sử dụng khi chưa có sự cho phép. Các ví dụ số chỉ nhằm mục đích giải thích và không phải là căn cứ cho quyết định y tế, kinh doanh hay đầu tư.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Каталог математики — математическая основа искусственного интеллекта

Справочник математики, которая используется в ИИ: **пятнадцать глав, 125 статей**. Основан на **MATH-01 ~ MATH-15** — всех инфографиках математического конспекта лаборатории. В каждой главе сотрудники (Доктор, Хару, Дрозофила, АбаБот, Сия, Моа, X1, X2, X3) ведут по очереди. Структура и уровень сложности взяты с сестринской серии [«Координаты: первый шаг»](https://adminmrobo.github.io/hello_space_lab/index.html), написано так, чтобы можно было начать с курса алгебры 9 класса.

- Сайт: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html
- Текст · Ан Сангсун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Чтобы сначала увидеть базу в виде истории: [Математика для ИИ — сохраняем числа и решаем за один раз](https://adminmrobo.github.io/math_for_ai_lab/) (в содержании рекомендует ассистент Хару)

## Язык

Эта серия доступна на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Что есть в каждой главе
1. Вопрос ведущего из ситуации и «Для тех, кто впервые — 3 строки»
2. **Статьи справочника** — все блоки исходного слайда без пропусков: сначала словами · один раз числами · школьная математика · ИИ · (свёрнутые) формулы
3. **Две смешные картинки** (пиксель-арт 16 бит; пока временные — `docs/IMAGE_PROMPTS.md`)
4. **Лаборатория** — калькулятор или график, который двигается; зачем этот метод / формула Хару; вывод Доктора
5. **Угол «Суждение ИИ»** — ищем ошибку в поспешном ответе АбаБота, квиз для проверки
6. **Комната Colab** — ① промпт для генеративного ИИ (копировать) ② реализованный код (открыть в Colab, .py/.ipynb) ③ результат запуска ④ задание на сравнение
7. Итоги · карточки терминов · где написано иначе, чем в исходнике · ограничения · указатель знаний (#kg) · пакет онтологии (#export)

## пятнадцать глав
| исходник | Файлы | ведущий | название | статьи | смешные картинки | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Доцент | Основы математики — переменные, выражения, функции | 8 | Шкаф переменных и упрямство констант / Сломанный автомат не функция | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Ассистент Хару | Основы линейной алгебры — скаляры, векторы, матрицы | 9 | X2, которую транспонировали / Единичная матрица — зеркало | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Исследователь-дрозофила | Векторные операции — сложение, скалярное произведение, длина, угол | 8 | Холодная война на угле 90° / Соревнование по длине | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | АбаБот | Матричные операции — умножение, транспонирование, обратная матрица | 8 | Скандал из-за AB ≠ BA / Проклятие нулевого определителя | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Сия | Системы линейных уравнений — Ax = b и линейная регрессия | 7 | Безнадёжная любовь параллельных прямых / Близнецы-уравнения | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Основы вероятности — события, сложение, умножение | 8 | Три нечётных подряд / Считали дважды — двойка | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Моа | Условная вероятность и Байес — убеждения, которые меняют новые сведения | 8 | Предательство теста 99% / Вера, которая растёт на доказательствах | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Основы статистики — среднее, дисперсия, квартили | 8 | Средний балл тянут 100 баллов / среднее одинаковое, а настроение в классе совершенно противоположное | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Распределения вероятностей — биномиальное, Пуассона, нормальное | 9 | Предсказание колл-центра по Пуассону / Очередь в колокольчатой форме | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Сия | Корреляция и ковариация — степень совместного движения | 8 | Мороженое и акулы / Ловушка r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | АбаБот | Основы анализа — предел, производная, интеграл | 9 | Диета с уменьшением h / Поезд цепного правила | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Ассистент Хару | Частные производные и градиент — наклоны по нескольким направлениям | 8 | Операция «спуск в тумане» / y на время замерзает! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Исследователь-дрозофила | Оптимизация — градиентный спуск и скорость обучения | 8 | Американские горки при скорости 1.1 / Улитка при α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Доцент | Собственные значения, собственные векторы и PCA — поиск главных осей данных | 8 | Упрямая стрелка / Сплющенное облако точек | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Итоги — справочник формул и практические примеры | 11 | Спор о формулах трёх X / Привратник ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Хару (путеводитель) | Содержание · поиск по справочнику · с чего начать | 125 | — | — |
| — | `practice/index.html` | шесть | Последняя глава · Практический полигон (`#shop` `#clinic` `#train` `#compress`, 12 миссий) | — | — | — |

## Папки
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Пересборка: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Проверка: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Авторское право
Исходные данные — инфографика математических заметок лаборатории (MATH-01~15). Имена персонажей, настройки и изображения не могут использоваться без разрешения правообладателя Ahn Sangsun. Числовые примеры приведены для пояснения и не являются основанием для медицинских, управленческих или инвестиционных решений.

---

<a id="en"></a>

# Math Guide for AI — The mathematical foundations for artificial intelligence

A reference book for the math used in AI, with **fifteen chapters and 125 entries**. Built on the lab's math-notes infographics **MATH-01 to MATH-15** in full, each chapter is guided in turn by a lab member (Dr., Haru, Fruit Fly, AbaBot, Sia, Moa, X1, X2, X3). Its structure and difficulty follow the sister series [First Steps in Coordinates](https://adminmrobo.github.io/hello_space_lab/index.html), written so that Grade 10 school math is enough to start.

- Site: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- To see the basics as a story first: [Mathematics for AI — Pack Data into Numbers, Solve It in One Go](https://adminmrobo.github.io/math_for_ai_lab/) (Haru recommends it from the contents page)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in your browser.
- Auto switch: when you first visit a Korean page, if your browser language is supported, you are moved to that language's version. If you arrive at a translated address, it opens as is.
- Add `?lang=en` (or a similar code) to the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## What each chapter contains
1. The guide's situational question and a "For first-time visitors — 3 lines" section
2. **Reference entries** — every box from the original slides: plain words first · one try with numbers · school math · how AI uses it · (folded) formula
3. **Two smiling pictures** (16-bit pixel style; temporary art for now — `docs/IMAGE_PROMPTS.md`)
4. **Lab** — one calculator or graph you move, why this method / Haru's formula box, Dr.'s theorem
5. **AI Judgment Corner** — find the mistakes in AbaBot's hasty answers, and take a quiz to check.
6. **Colab practice room** — ① generative-AI practice prompt (copy) ② working implementation code (open in Colab, .py/.ipynb) ③ run result ④ comparison exercise
7. Summary · glossary cards · where we wrote it differently from the original · limits · knowledge index (#kg) and ontology export (#export)

## Fifteen chapters
| Original | Files | Guide | Title | Entries | Smiling pictures | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doctor | Math basics — variables, expressions, functions | 8 | Variables in a wardrobe, constants with stubborn habits / A broken vending machine is not a function | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Assistant Haru | Linear algebra basics — scalars, vectors, matrices | 9 | X2 transposed / The identity matrix is a mirror | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruit Fly Researcher | Vector operations — addition, dot product, length, angle | 8 | The cold war at 90° / The length-bragging contest | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matrix operations — multiplication, transpose, inverse | 8 | The AB ≠ BA scandal / The curse of a zero determinant | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Linear systems — Ax = b and linear regression | 7 | A parallel line's one-sided love / Twin equations | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Probability basics — events, addition, multiplication | 8 | Three odd numbers in a row / Counting the 2 twice | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Conditional probability and Bayes — beliefs revised by new information | 8 | The betrayal of the 99% test / A belief that grows on evidence | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistics basics — mean, variance, quartiles | 8 | A 100 that dragged the average / Same average, opposite class mood | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Probability distributions — binomial, Poisson, normal | 9 | The Poisson forecast of a call center / Lining up in a bell curve | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Correlation and covariance — how much things move together | 8 | Ice cream and sharks / The trap of r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Calculus basics — limits, derivatives, integrals | 9 | A diet that shrinks h / The chain-rule train | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Assistant Haru | Partial derivatives and gradients — slopes in many directions | 8 | The downhill plan in fog / y freezes for a moment! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruit Fly Researcher | Optimization — gradient descent and learning rate | 8 | The rollercoaster of learning rate 1.1 / The snail of α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doctor | Eigenvalues, eigenvectors and PCA — finding the principal axes of data | 8 | The stubborn arrow / A flattened point cloud | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Summary — formula reference and worked examples | 11 | The tug-of-war between the three X's formulas / The ReLU gatekeeper | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (route guide) | Contents · reference search · where to start | 125 | — | — |
| — | `practice/index.html` | Four | Final chapter · Practice room (`#shop` `#clinic` `#train` `#compress`, 12 missions) | — | — | — |

## Folders
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Rebuild: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Checks: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Copyright
The source material is the lab's math notebook infographics (MATH-01 to 15). The character names, settings, and artwork belong to the copyright holder, Ahn Sangsun, and may not be used without permission. The numeric examples are for illustration only and are not a basis for medical, business, or investment decisions.

---

<a id="zh"></a>

# 数学图鉴 — 人工智能的数学基础

这是一本可以按词查阅的图鉴，收录了人工智能用到的数学，共**十五章、125 个条目**。以研究所数学笔记信息图 **MATH-01 ~ MATH-15** 全部为基础，每章由研究所成员（博士·Haru·果蝇·算盘宝·西娅·茉雅·X1·X2·X3）轮流讲解。结构与难度以姊妹篇 [坐标入门](https://adminmrobo.github.io/hello_space_lab/index.html) 为范本，写成高中一年级数学即可开始的样子。

- 网站：https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html
- 文 · 安相善（(株)M-Robo 代表）· [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 想先用故事了解基础内容：[人工智能的数学 — 用数字装下，一次求解](https://adminmrobo.github.io/math_for_ai_lab/)（在目录中由助理 Haru 推荐）

## 语言

本系列有韩语原文和六个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，就会切换到该语言版本。若以译本地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 每章包含的内容
1. 讲解角色的情境提问与「给初次来访者的 — 三行」
2. **图鉴条目** — 原始幻灯片的方框一个不落：用话说 · 用数字试一次 · 用中学数学看 · 在 AI 里怎么用 · （可折叠的）公式
3. **两幅微笑画**（16 位像素风，目前为临时画作 — `docs/IMAGE_PROMPTS.md`）
4. **实验室** — 一个可亲手拨动的计算器·图表，为什么是这个方法 / Haru 的公式框，博士的定理
5. **AI 判断角** — 从算盘宝草率的答案中找出错误，确认小测验
6. **Colab 实习室** — ① 生成式 AI 实习提示词（可复制）② 实际实现代码（在 Colab 中打开，.py/.ipynb）③ 运行结果 ④ 对比作业
7. 总结 · 术语卡片 · 与原始资料不同之处 · 局限 · 知识索引（#kg）·本体论打包（#export）

## 十五章
| 原始资料 | 文件 | 导览 | 标题 | 条目 | 微笑画 | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 博士 | 数学基础 — 变量·式·函数 | 8 | 变量的衣柜，常数的固执 / 坏掉的自动售货机不是函数 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 助理 Haru | 线性代数基础 — 标量·向量·矩阵 | 9 | 被转置的 X2 / 单位矩阵是镜子 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 助理 果蝇 | 向量运算 — 加法·内积·长度·夹角 | 8 | 夹角 90° 的冷战 / 长度大赛 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 助理 算盘宝 | 矩阵运算 — 乘法·转置·逆矩阵 | 8 | AB ≠ BA 风波 / 行列式为 0 的诅咒 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 西娅 | 线性方程组 — Ax = b 与线性回归 | 7 | 平行线的单相思 / 双胞胎方程 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 概率基础 — 事件·加法·乘法 | 8 | 连续三次奇数的事件 / 数了两次的 2 点 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 茉雅 | 条件概率与贝叶斯 — 用新信息修正信念 | 8 | 99% 检验的背叛 / 靠证据成长的信念 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 统计基础 — 平均·方差·四分位 | 8 | 被 100 分拉高的平均 / 平均相同，班级气氛却截然相反 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 概率分布 — 二项·泊松·正态 | 9 | 呼叫中心的泊松预言 / 钟形排队 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 西娅 | 相关与协方差 — 一起变动的程度 | 8 | 冰淇淋与鲨鱼 / r = 0 的陷阱 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 助理 算盘宝 | 微积分基础 — 极限·导数·积分 | 9 | 缩小 h 的减肥法 / 链式法则火车 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 助理 Haru | 偏导数与梯度 — 多个方向的斜率 | 8 | 雾中下山行动 / y 暂时冻结！ | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 助理 果蝇 | 优化 — 梯度下降与学习率 | 8 | 学习率 1.1 的过山车 / α = 0.0001 的蜗牛 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 博士 | 特征值·特征向量与 PCA — 找出数据的主轴 | 8 | 固执的箭头 / 被压扁的点云 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 总复习 — 公式图鉴与实战示例 | 11 | X 三人组的公式拉锯 / ReLU 门卫 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru（导览） | 目录 · 图鉴检索 · 先看哪里 | 125 | — | — |
| — | `practice/index.html` | 四 | 最后一章 · 实战练习场（`#shop` `#clinic` `#train` `#compress`，共12个任务） | — | — | — |

## 文件夹
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

重新生成：`python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
检查：`python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 版权
原始资料为研究所数学笔记信息图（MATH-01~15）。角色名称、设定和插图未经版权所有者安尚善的许可不得使用。数字示例仅供说明，不作为医疗、经营或投资判断的依据。

---

<a id="ja"></a>

# 数理図鑑 — AIのための数理的基礎

Ein Lexikon, in dem man die Mathematik nachschlagen kann, die in der KI verwendet wird — **fünfzehn Kapitel, 125 Einträge**. Es beruht auf der gesamten Laborquellnotiz **MATH-01 bis MATH-15**, und in jedem Kapitel führt das Laborteam (Dr., Haru, Fruchtfliege, Abacus, Sia, Moa, X1, X2, X3) reihum. Aufbau und Schwierigkeitsgrad orientieren sich am Schwesterprojekt [Erster Schritt zu Koordinaten](https://adminmrobo.github.io/hello_space_lab/index.html) und sind so geschrieben, dass man mit Mathematik aus der ersten Klasse der Oberstufe beginnen kann.

- Website: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html
- Text · Ahn Sangsun (Geschäftsführer der M-Robo GmbH) · [Über die Autorin bzw. den Autor](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Wenn Sie die Grundlagen zuerst als Geschichte sehen möchten: [Mathematik für KI — Mit Zahlen festhalten, in einem Zug lösen](https://adminmrobo.github.io/math_for_ai_lab/) (im Inhalt von Assistentin Haru empfohlen)

## Sprache

Diese Reihe ist im koreanischen Original und in sechs Fremdsprachfassungen verfügbar.

- Auswahl: Im Sprachauswahlfeld oben im Menü oder im 🌐-Banner unten rechts wählen. Die gewählte Sprache wird im Browser gespeichert.
- Automatischer Wechsel: Wer die koreanische Seite zum ersten Mal aufruft und dessen Browsersprache unterstützt wird, wird in die Sprachfassung umgeleitet. Wer über eine Übersetzungsadresse kommt, bleibt dort.
- Mit `?lang=en` am Ende der Adresse öffnet sich die Seite direkt in dieser Sprache.
- Dateien der Sprachfassungen haben das Muster `Name.Sprachcode.html`.

<!-- i18n:langtable -->
| Sprache | Dateiname | Direkt ansehen |
|---|---|---|
| 한국어 | `index.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Was in jedem Kapitel steckt
1. Die Situationsfrage der führenden Figur und „Für Neulinge — 3 Zeilen“
2. **Lexikoneinträge** — alle Kästen der Quellfolien ohne Auslassung: zuerst mit Worten · einmal mit Zahlen durchrechnen · aus Sicht der Schulmathematik · in der KI · (einklappbare) Formel
3. **Zwei lächelnde Bilder** (16-Bit-Pixelstil, derzeit Platzhalterbilder — `docs/IMAGE_PROMPTS.md`)
4. **Experimentierlabor** — ein Rechner oder Diagramm zum direkten Bewegen, warum diese Methode / Harus Formelkasten, Dr.s Lehrsatz
5. **KI-Urteilsecke** — Fehlerfindung in den voreiligen Antworten von Abacus, Kontrollquiz
6. **Colab-Übungsraum** — ① Übungs-Prompt für generative KI (zum Kopieren) ② tatsächlich lauffähiger Code (in Colab öffnen, .py/.ipynb) ③ Ausgabe ④ Vergleichsauftrag
7. Zusammenfassung · Begriffskarten · Abweichungen von der Quelle · Grenzen · Wissensindex (#kg) · Ontologie-Paket (#export)

## Fünfzehn Kapitel
| Quelle | ファイル | Führung | Titel | Einträge | Lächelnde Bilder | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Dr. | Grundlagen der Mathematik — Variablen, Terme, Funktionen | 8 | Der Kleiderschrank der Variablen, der Eigensinn der Konstanten / Ein kaputter Automat ist keine Funktion | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Haru | Grundlagen der linearen Algebra — Skalare, Vektoren, Matrizen | 9 | Das transponierte X2 / Die Einheitsmatrix ist ein Spiegel | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruchtfliege | Vektoroperationen — Addition, inneres Produkt, Länge, Winkel | 8 | Der Kälte-Krieg bei 90° / Der Wettbewerb um die Länge | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Abacus | Matrixoperationen — Multiplikation, Transposition, Inverse | 8 | Das AB ≠ BA-Durcheinander / Der Fluch der Determinante 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Lineare Gleichungssysteme — Ax = b und lineare Regression | 7 | Die einseitige Liebe der Parallelen / Zwillingsgleichungen | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Grundlagen der Wahrscheinlichkeit — Ereignisse, Addition, Multiplikation | 8 | Dreimal hintereinander ungerade / Die zweimal gezählte 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Bedingte Wahrscheinlichkeit und Bayes — Überzeugungen, die sich mit neuer Information ändern | 8 | Der Verrat des 99-%-Tests / Eine Überzeugung, die von Belegen lebt | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Grundlagen der Statistik — Mittelwert, Varianz, Quartile | 8 | Die 100 Punkte, die den Schnitt verzerren / Gleicher Schnitt, gegensätzliche Stimmung in der Klasse | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Wahrscheinlichkeitsverteilungen — Binomial, Poisson, Normal | 9 | Die Poisson-Prophezeiung des Callcenters / Die glockenförmige Warteschlange | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Korrelation und Kovarianz — wie stark Größen gemeinsam schwanken | 8 | Eiscreme und Haie / Die Falle von r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Abacus | Grundlagen der Analysis — Grenzwert, Ableitung, Integral | 9 | Diät mit kleiner werdendem h / Die Kettenregel als Zug | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Haru | Partielle Ableitungen und Gradient — Steigungen in mehreren Richtungen | 8 | Der Abstieg im Nebel / y friert kurz ein! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruchtfliege | Optimierung — Gradientenabstieg und Lernrate | 8 | Die Achterbahn bei Lernrate 1,1 / Die Schnecke bei α = 0,0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Dr. | Eigenwerte, Eigenvektoren und PCA — die Hauptachsen der Daten finden | 8 | Der eigensinnige Pfeil / Die plattgedrückte Punktwolke | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Gesamtübersicht — Formelreferenz und praktische Beispiele | 11 | Das Seilziehen der X-Trio-Formeln / Der ReLU-Türsteher | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (Wegweiser) | Inhalt · Lexikonsuche · Zuerst hier lesen | 125 | — | — |
| — | `practice/index.html` | Sechs | 最終章 · 実践練習場（`#shop` `#clinic` `#train` `#compress`、ミッション12個） | — | — | — |

## フォルダ
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

作り直し: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
検査: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 著作権
原資料は研究所の数学ノートのインフォグラフィック（MATH-01〜15）です。キャラクターの名前・設定・絵は著作権者のアン・サンソン（Ahn Sangsun）の許可なく使用できません。数値例は説明用であり、医療・経営・投資の判断の根拠ではありません。

---

<a id="uz"></a>

# Matematik lugʻat — Sun'iy intellekt uchun matematik asoslar

Sun'iy intellektda ishlatiladigan matematikani **oʻn besh bob, 125 ta modda**da qidirib koʻradigan lugʻat. Tadqiqot laboratoriyasining matematik daftar infografikasi **MATH-01 ~ MATH-15** toʻliq asos qilingan; har bobda tadqiqot xodimlari (Doktor, Haru, pashsha, AbaBot, Sena, Moa, X1, X2, X3) navbatma-navbat tushuntiradi. Tuzilishi va darajasi qoʻshni [Koordinatalar birinchi qadami](https://adminmrobo.github.io/hello_space_lab/index.html) seriyasidan namuna olingan, 9-sinf algebra bilan boshlash mumkin qilib yozilgan.

- Sayt: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Asosiy mazmunni avval hikoya shaklida koʻrish uchun: [Sun'iy intellekt uchun matematika — soʻzlar bilan jamlab, bir zarbda yechish](https://adminmrobo.github.io/math_for_ai_lab/) (mundarijada Yordamchi Haru tavsiya qiladi)

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nashrda koʻriladi.

- Tanlash: sahifa yuqori menyusidagi 🌐 til tanlash ro'yxati yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Hoziroq ko‘rish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Har bobda nimalar bor
1. Yoʻriqnoma xodimining vaziyat savoli va «Birinchi marta kelganlarga — 3 qator»
2. **Lugʻat moddalari** — asl slaydlardagi hech bir qutini tashlamasdan: avval soʻz bilan · sonda bir marta sinab koʻring · maktab matematikasi bilan · AIda · (yigʻiladigan) formula
3. **Kulgili rasm 2 ta** (16 bitli piksel uslubi, hozircha vaqtinchalik rasm — `docs/IMAGE_PROMPTS.md`)
4. **Tajriba stendi** — oʻzingiz harakatlantiradigan hisoblagich yoki grafik 1 ta, nega bu usul / Haruning formula qutisi, Doktorning teoremasi
5. **AI hukm burchagi** — AbaBotning shoshqaloq javobidagi xatoni topish, tekshiruv savollari
6. **Colab mashgʻulot xonasi** — ① generativ AI uchun mashq soʻrovi (nusxalash) ② amaldagi kod (Colabda ochish, .py/.ipynb) ③ bajarish natijasi ④ solishtirish vazifasi
7. Xulosa · tushunchalar kartochkasi · asl nusxadan farq · cheklov · bilimlar indeksi (#kg) · ontologiya toʻplami (#export)

## Oʻn besh bob
| Asl nusxa | Fayllar | Yoʻriqnoma | Sarlavha | Moddalar | Kulgili rasm | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doktor | Matematik asoslar — oʻzgaruvchi, ifoda, funksiya | 8 | Oʻzgaruvchilar javonchasi va doimiylarning qaysarligi / Buzilgan avtomat funksiya emas | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Yordamchi Haru | Chiziqli algebra asoslari — skalyar, vektor, matritsa | 9 | Transpozitsiya qilingan X2 / Birlik matritsa — ko'zgu | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Yordamchi pashsha | Vektor amallari — qoʻshish, ichki koʻpaytma, uzunlik, burchak | 8 | 90° burchakdagi sovuq urush / Uzunlik tanlovi | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matritsa amallari — koʻpaytma, transpozitsiya, teskari matritsa | 8 | AB ≠ BA janjali / Determinant 0 la'nati | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sena | Chiziqli tenglamalar sistemasi — Ax = b va chiziqli regressiya | 7 | Parallel chiziqlarning yashirin muhabbati / Egizak tenglamalar | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Ehtimollik asoslari — hodisa, qoʻshish, koʻpaytma | 8 | Uch marta ketma-ket toq hodisa / Ikki marta sanalgan 2-raqam | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Shartli ehtimollik va Bayes — yangi maʼlumot bilan tuzatiladigan ishonch | 8 | 99% tekshiruvning xiyonati / Dalil bilan oʻsadigan ishonch | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistika asoslari — oʻrtacha, dispersiya, kvartil | 8 | Oʻrtachani tortib ketgan 100 ball / Oʻrtacha bir xil, sinf ruhi aksincha | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Ehtimollik taqsimotlari — binomial, Puasson, normal | 9 | Call-markazning Puasson bashorati / Qoʻngʻiroq shaklidagi navbat | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sena | Korrelyatsiya va kovariatsiya — birgalikda oʻzgarish darajasi | 8 | Muz krem va akula / r = 0 tuzogʻi | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Differensial hisob asoslari — limit, hosila, integral | 9 | h ni kamaytirish diyeti / Zanjir qoidasi poyezdi | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Yordamchi Haru | Xususiy hosila va gradient — bir necha yoʻnalishdagi qiyalik | 8 | Tuman ichida pastga tushish / y bir zumga muz! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Yordamchi pashsha | Optimallashtirish — gradient tushishi va oʻrganish tezligi | 8 | Oʻrganish tezligi 1.1 bilan rollercoaster / α = 0.0001 salyangoz | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doktor | Xos qiymatlar, xos vektorlar va PCA — maʼlumotning asosiy oʻqini topish | 8 | Qaysar strelka / Yassilashgan nuqtalar buluti | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Umumiy takror — formulalar lugʻati va amaliy misollar | 11 | X uchligining formula tortishuvi / ReLU darvozabon | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (yoʻl boshlovchi) | Mundarija · lugʻatdan qidirish · avval qarash joylari | 125 | — | — |
| — | `practice/index.html` | toʻrt | Oxirgi bob · Amaliy mashq zali (`#shop` `#clinic` `#train` `#compress`, 12 ta topshiriq) | — | — | — |

## Papka
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Qayta yaratish: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Tekshiruv: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Mualliflik huquqi
Manba ma'lumotlari — tadqiqot laboratoriyasining matematik eslatma infografikasi (MATH-01~15). Personajlar nomi, sozlamalari va rasmlari huquq egasi Ahn Sangsun ruxsatisiz ishlatilishi mumkin emas. Raqamli misollar tushuntirish uchun berilgan va tibbiy, tijorat yoki investitsiya qarorlari uchun asos bo'lmaydi.

---

<a id="ru"></a>

# Каталог математики — математическая основа искусственного интеллекта

Справочник математики, которая используется в ИИ: **пятнадцать глав, 125 статей**. Основан на **MATH-01 ~ MATH-15** — всех инфографиках математического конспекта лаборатории. В каждой главе сотрудники (Доктор, Хару, Дрозофила, АбаБот, Сия, Моа, X1, X2, X3) ведут по очереди. Структура и уровень сложности взяты с сестринской серии [«Координаты: первый шаг»](https://adminmrobo.github.io/hello_space_lab/index.html), написано так, чтобы можно было начать с курса алгебры 9 класса.

- Сайт: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html
- Текст · Ан Сангсун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Чтобы сначала увидеть базу в виде истории: [Математика для ИИ — сохраняем числа и решаем за один раз](https://adminmrobo.github.io/math_for_ai_lab/) (в содержании рекомендует ассистент Хару)

## Язык

Эта серия доступна на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Что есть в каждой главе
1. Вопрос ведущего из ситуации и «Для тех, кто впервые — 3 строки»
2. **Статьи справочника** — все блоки исходного слайда без пропусков: сначала словами · один раз числами · школьная математика · ИИ · (свёрнутые) формулы
3. **Две смешные картинки** (пиксель-арт 16 бит; пока временные — `docs/IMAGE_PROMPTS.md`)
4. **Лаборатория** — калькулятор или график, который двигается; зачем этот метод / формула Хару; вывод Доктора
5. **Угол «Суждение ИИ»** — ищем ошибку в поспешном ответе АбаБота, квиз для проверки
6. **Комната Colab** — ① промпт для генеративного ИИ (копировать) ② реализованный код (открыть в Colab, .py/.ipynb) ③ результат запуска ④ задание на сравнение
7. Итоги · карточки терминов · где написано иначе, чем в исходнике · ограничения · указатель знаний (#kg) · пакет онтологии (#export)

## пятнадцать глав
| исходник | Файлы | ведущий | название | статьи | смешные картинки | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Доцент | Основы математики — переменные, выражения, функции | 8 | Шкаф переменных и упрямство констант / Сломанный автомат не функция | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Ассистент Хару | Основы линейной алгебры — скаляры, векторы, матрицы | 9 | X2, которую транспонировали / Единичная матрица — зеркало | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Исследователь-дрозофила | Векторные операции — сложение, скалярное произведение, длина, угол | 8 | Холодная война на угле 90° / Соревнование по длине | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | АбаБот | Матричные операции — умножение, транспонирование, обратная матрица | 8 | Скандал из-за AB ≠ BA / Проклятие нулевого определителя | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Сия | Системы линейных уравнений — Ax = b и линейная регрессия | 7 | Безнадёжная любовь параллельных прямых / Близнецы-уравнения | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Основы вероятности — события, сложение, умножение | 8 | Три нечётных подряд / Считали дважды — двойка | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Моа | Условная вероятность и Байес — убеждения, которые меняют новые сведения | 8 | Предательство теста 99% / Вера, которая растёт на доказательствах | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Основы статистики — среднее, дисперсия, квартили | 8 | Средний балл тянут 100 баллов / среднее одинаковое, а настроение в классе совершенно противоположное | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Распределения вероятностей — биномиальное, Пуассона, нормальное | 9 | Предсказание колл-центра по Пуассону / Очередь в колокольчатой форме | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Сия | Корреляция и ковариация — степень совместного движения | 8 | Мороженое и акулы / Ловушка r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | АбаБот | Основы анализа — предел, производная, интеграл | 9 | Диета с уменьшением h / Поезд цепного правила | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Ассистент Хару | Частные производные и градиент — наклоны по нескольким направлениям | 8 | Операция «спуск в тумане» / y на время замерзает! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Исследователь-дрозофила | Оптимизация — градиентный спуск и скорость обучения | 8 | Американские горки при скорости 1.1 / Улитка при α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Доцент | Собственные значения, собственные векторы и PCA — поиск главных осей данных | 8 | Упрямая стрелка / Сплющенное облако точек | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Итоги — справочник формул и практические примеры | 11 | Спор о формулах трёх X / Привратник ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Хару (путеводитель) | Содержание · поиск по справочнику · с чего начать | 125 | — | — |
| — | `practice/index.html` | шесть | Последняя глава · Практический полигон (`#shop` `#clinic` `#train` `#compress`, 12 миссий) | — | — | — |

## Папки
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Пересборка: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Проверка: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Авторское право
Исходные данные — инфографика математических заметок лаборатории (MATH-01~15). Имена персонажей, настройки и изображения не могут использоваться без разрешения правообладателя Ahn Sangsun. Числовые примеры приведены для пояснения и не являются основанием для медицинских, управленческих или инвестиционных решений.

---

<a id="vi"></a>

# Sổ tay toán — Nền tảng toán học cho trí tuệ nhân tạo

Đây là từ điển để tra cứu **mười lăm chương, 125 mục** toán học dùng trong trí tuệ nhân tạo. Dựa trên toàn bộ infographic sổ tay toán của phòng nghiên cứu **MATH-01 ~ MATH-15**, mỗi chương được các thành viên phòng nghiên cứu (tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·X1·X2·X3) thay nhau hướng dẫn. Cấu trúc và độ khó lấy [Bước đi đầu tiên với tọa độ](https://adminmrobo.github.io/hello_space_lab/index.html) làm mẫu, được viết để bắt đầu từ toán lớp 10.

- Trang: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html
- Văn bản · An Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Nếu muốn xem nội dung nền tảng dưới dạng câu chuyện trước: [Toán cho trí tuệ nhân tạo — gói dữ liệu, giải một lần](https://adminmrobo.github.io/math_for_ai_lab/) (trợ lý Haru đã giới thiệu trong mục lục)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì có trong mỗi chương
1. Câu hỏi tình huống của người hướng dẫn và "Gửi người mới — 3 dòng"
2. **Mục từ điển** — không bỏ sót hộp nào trong slide gốc: bằng lời trước · thử bằng số một lần · nhìn bằng toán phổ thông · trong AI · công thức (gấp lại)
3. **Hai tranh vui** (phong cách pixel 16-bit, hiện là tranh tạm — `docs/IMAGE_PROMPTS.md`)
4. **Phòng thí nghiệm** — một máy tính·đồ thị tương tác, tại sao phương pháp này / hộp công thức của Haru, định lý của tiến sĩ
5. **Góc phán đoán AI** — tìm chỗ sai trong câu trả lời vội vàng của AbaBot, quiz kiểm tra
6. **Phòng thực hành Colab** — ① prompt thực hành AI tạo sinh (sao chép) ② mã triển khai thực tế (mở trên Colab, .py/.ipynb) ③ kết quả chạy ④ bài tập so sánh
7. Tóm tắt · thẻ thuật ngữ · chỗ viết khác bản gốc · giới hạn · chỉ mục tri thức (#kg)·gói ontology (#export)

## Mười lăm chương
| Bản gốc | Tệp | Hướng dẫn | Tiêu đề | Mục | Tranh vui | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Tiến sĩ | Nền tảng toán — biến·biểu thức·hàm | 8 | Tủ quần áo của biến, sự cố chấp của hằng / Máy bán hàng hỏng không phải là hàm | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Trợ lý Haru | Nền tảng đại số tuyến tính — vô hướng·vector·ma trận | 9 | X2 bị chuyển vị / ma trận đơn vị là cái gương | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Trợ lý Ruồi giấm | Phép toán vector — cộng·tích vô hướng·độ dài·góc | 8 | Chiến tranh lạnh ở góc 90° / cuộc thi khoe độ dài | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Trợ lý AbaBot | Phép toán ma trận — nhân·chuyển vị·nghịch đảo | 8 | Vụ AB ≠ BA / lời nguyền định thức 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Hệ phương trình tuyến tính — Ax = b và hồi quy tuyến tính | 7 | Tình yêu đơn phương của hai đường song song / hai phương trình sinh đôi | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Nền tảng xác suất — biến cố·cộng·nhân | 8 | Biến cố lẻ ba lần liên tiếp / đếm hai lần mặt 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Xác suất có điều kiện và Bayes — niềm tin được sửa bởi thông tin mới | 8 | Phản bội của xét nghiệm 99% / niềm tin lớn lên nhờ bằng chứng | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Nền tảng thống kê — trung bình·phương sai·tứ phân vị | 8 | Điểm 100 kéo trung bình lên / trung bình bằng nhau mà không khí lớp hoàn toàn ngược | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Phân phối xác suất — nhị thức·Poisson·chuẩn | 9 | Dự báo Poisson của tổng đài / hàng xếp theo hình chuông | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Tương quan và hiệp phương sai — mức độ cùng biến thiên | 8 | Kem và cá mập / cái bẫy của r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Trợ lý AbaBot | Nền tảng vi tích phân — giới hạn·đạo hàm·tích phân | 9 | Ăn kiêng bằng cách giảm h / đoàn tàu quy tắc dây chuyền | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Trợ lý Haru | Đạo hàm riêng và gradient — độ dốc theo nhiều hướng | 8 | Chiến dịch xuống núi trong sương mù / y đóng băng tạm thời! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Trợ lý Ruồi giấm | Tối ưu — hạ gradient và tốc độ học | 8 | Tàu lượn của tốc độ học 1.1 / con sên của α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Tiến sĩ | Trị riêng·vector riêng và PCA — tìm trục chính của dữ liệu | 8 | Mũi tên cố chấp / đám mây điểm bị dẹt | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Tổng kết — bảng công thức và ví dụ thực hành | 11 | Cuộc giằng co công thức của bộ ba X / cửa ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (hướng dẫn) | Mục lục · tra cứu từ điển · nên xem trước | 125 | — | — |
| — | `practice/index.html` | Bốn | Trang cuối · Phòng luyện tập thực hành (`#shop` `#clinic` `#train` `#compress`, 12 nhiệm vụ) | — | — | — |

## Thư mục
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Dựng lại: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Kiểm tra: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Bản quyền
Dữ liệu gốc là infographic ghi chú toán của Viện nghiên cứu (MATH-01~15). Tên nhân vật, thiết lập và hình vẽ thuộc bản quyền của tác giả Ahn Sangsun, không được sử dụng khi chưa có sự cho phép. Các ví dụ số chỉ nhằm mục đích giải thích và không phải là căn cứ cho quyết định y tế, kinh doanh hay đầu tư.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Sổ tay toán — Nền tảng toán học cho trí tuệ nhân tạo

Đây là từ điển để tra cứu **mười lăm chương, 125 mục** toán học dùng trong trí tuệ nhân tạo. Dựa trên toàn bộ infographic sổ tay toán của phòng nghiên cứu **MATH-01 ~ MATH-15**, mỗi chương được các thành viên phòng nghiên cứu (tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·X1·X2·X3) thay nhau hướng dẫn. Cấu trúc và độ khó lấy [Bước đi đầu tiên với tọa độ](https://adminmrobo.github.io/hello_space_lab/index.html) làm mẫu, được viết để bắt đầu từ toán lớp 10.

- Trang: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html
- Văn bản · An Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Nếu muốn xem nội dung nền tảng dưới dạng câu chuyện trước: [Toán cho trí tuệ nhân tạo — gói dữ liệu, giải một lần](https://adminmrobo.github.io/math_for_ai_lab/) (trợ lý Haru đã giới thiệu trong mục lục)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì có trong mỗi chương
1. Câu hỏi tình huống của người hướng dẫn và "Gửi người mới — 3 dòng"
2. **Mục từ điển** — không bỏ sót hộp nào trong slide gốc: bằng lời trước · thử bằng số một lần · nhìn bằng toán phổ thông · trong AI · công thức (gấp lại)
3. **Hai tranh vui** (phong cách pixel 16-bit, hiện là tranh tạm — `docs/IMAGE_PROMPTS.md`)
4. **Phòng thí nghiệm** — một máy tính·đồ thị tương tác, tại sao phương pháp này / hộp công thức của Haru, định lý của tiến sĩ
5. **Góc phán đoán AI** — tìm chỗ sai trong câu trả lời vội vàng của AbaBot, quiz kiểm tra
6. **Phòng thực hành Colab** — ① prompt thực hành AI tạo sinh (sao chép) ② mã triển khai thực tế (mở trên Colab, .py/.ipynb) ③ kết quả chạy ④ bài tập so sánh
7. Tóm tắt · thẻ thuật ngữ · chỗ viết khác bản gốc · giới hạn · chỉ mục tri thức (#kg)·gói ontology (#export)

## Mười lăm chương
| Bản gốc | Tệp | Hướng dẫn | Tiêu đề | Mục | Tranh vui | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Tiến sĩ | Nền tảng toán — biến·biểu thức·hàm | 8 | Tủ quần áo của biến, sự cố chấp của hằng / Máy bán hàng hỏng không phải là hàm | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Trợ lý Haru | Nền tảng đại số tuyến tính — vô hướng·vector·ma trận | 9 | X2 bị chuyển vị / ma trận đơn vị là cái gương | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Trợ lý Ruồi giấm | Phép toán vector — cộng·tích vô hướng·độ dài·góc | 8 | Chiến tranh lạnh ở góc 90° / cuộc thi khoe độ dài | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Trợ lý AbaBot | Phép toán ma trận — nhân·chuyển vị·nghịch đảo | 8 | Vụ AB ≠ BA / lời nguyền định thức 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Hệ phương trình tuyến tính — Ax = b và hồi quy tuyến tính | 7 | Tình yêu đơn phương của hai đường song song / hai phương trình sinh đôi | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Nền tảng xác suất — biến cố·cộng·nhân | 8 | Biến cố lẻ ba lần liên tiếp / đếm hai lần mặt 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Xác suất có điều kiện và Bayes — niềm tin được sửa bởi thông tin mới | 8 | Phản bội của xét nghiệm 99% / niềm tin lớn lên nhờ bằng chứng | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Nền tảng thống kê — trung bình·phương sai·tứ phân vị | 8 | Điểm 100 kéo trung bình lên / trung bình bằng nhau mà không khí lớp hoàn toàn ngược | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Phân phối xác suất — nhị thức·Poisson·chuẩn | 9 | Dự báo Poisson của tổng đài / hàng xếp theo hình chuông | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Tương quan và hiệp phương sai — mức độ cùng biến thiên | 8 | Kem và cá mập / cái bẫy của r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Trợ lý AbaBot | Nền tảng vi tích phân — giới hạn·đạo hàm·tích phân | 9 | Ăn kiêng bằng cách giảm h / đoàn tàu quy tắc dây chuyền | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Trợ lý Haru | Đạo hàm riêng và gradient — độ dốc theo nhiều hướng | 8 | Chiến dịch xuống núi trong sương mù / y đóng băng tạm thời! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Trợ lý Ruồi giấm | Tối ưu — hạ gradient và tốc độ học | 8 | Tàu lượn của tốc độ học 1.1 / con sên của α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Tiến sĩ | Trị riêng·vector riêng và PCA — tìm trục chính của dữ liệu | 8 | Mũi tên cố chấp / đám mây điểm bị dẹt | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Tổng kết — bảng công thức và ví dụ thực hành | 11 | Cuộc giằng co công thức của bộ ba X / cửa ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (hướng dẫn) | Mục lục · tra cứu từ điển · nên xem trước | 125 | — | — |
| — | `practice/index.html` | Bốn | Trang cuối · Phòng luyện tập thực hành (`#shop` `#clinic` `#train` `#compress`, 12 nhiệm vụ) | — | — | — |

## Thư mục
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Dựng lại: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Kiểm tra: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Bản quyền
Dữ liệu gốc là infographic ghi chú toán của Viện nghiên cứu (MATH-01~15). Tên nhân vật, thiết lập và hình vẽ thuộc bản quyền của tác giả Ahn Sangsun, không được sử dụng khi chưa có sự cho phép. Các ví dụ số chỉ nhằm mục đích giải thích và không phải là căn cứ cho quyết định y tế, kinh doanh hay đầu tư.

---

<a id="en"></a>

# Math Guide for AI — The mathematical foundations for artificial intelligence

A reference book for the math used in AI, with **fifteen chapters and 125 entries**. Built on the lab's math-notes infographics **MATH-01 to MATH-15** in full, each chapter is guided in turn by a lab member (Dr., Haru, Fruit Fly, AbaBot, Sia, Moa, X1, X2, X3). Its structure and difficulty follow the sister series [First Steps in Coordinates](https://adminmrobo.github.io/hello_space_lab/index.html), written so that Grade 10 school math is enough to start.

- Site: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- To see the basics as a story first: [Mathematics for AI — Pack Data into Numbers, Solve It in One Go](https://adminmrobo.github.io/math_for_ai_lab/) (Haru recommends it from the contents page)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in your browser.
- Auto switch: when you first visit a Korean page, if your browser language is supported, you are moved to that language's version. If you arrive at a translated address, it opens as is.
- Add `?lang=en` (or a similar code) to the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## What each chapter contains
1. The guide's situational question and a "For first-time visitors — 3 lines" section
2. **Reference entries** — every box from the original slides: plain words first · one try with numbers · school math · how AI uses it · (folded) formula
3. **Two smiling pictures** (16-bit pixel style; temporary art for now — `docs/IMAGE_PROMPTS.md`)
4. **Lab** — one calculator or graph you move, why this method / Haru's formula box, Dr.'s theorem
5. **AI Judgment Corner** — find the mistakes in AbaBot's hasty answers, and take a quiz to check.
6. **Colab practice room** — ① generative-AI practice prompt (copy) ② working implementation code (open in Colab, .py/.ipynb) ③ run result ④ comparison exercise
7. Summary · glossary cards · where we wrote it differently from the original · limits · knowledge index (#kg) and ontology export (#export)

## Fifteen chapters
| Original | Files | Guide | Title | Entries | Smiling pictures | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doctor | Math basics — variables, expressions, functions | 8 | Variables in a wardrobe, constants with stubborn habits / A broken vending machine is not a function | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Assistant Haru | Linear algebra basics — scalars, vectors, matrices | 9 | X2 transposed / The identity matrix is a mirror | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruit Fly Researcher | Vector operations — addition, dot product, length, angle | 8 | The cold war at 90° / The length-bragging contest | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matrix operations — multiplication, transpose, inverse | 8 | The AB ≠ BA scandal / The curse of a zero determinant | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Linear systems — Ax = b and linear regression | 7 | A parallel line's one-sided love / Twin equations | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Probability basics — events, addition, multiplication | 8 | Three odd numbers in a row / Counting the 2 twice | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Conditional probability and Bayes — beliefs revised by new information | 8 | The betrayal of the 99% test / A belief that grows on evidence | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistics basics — mean, variance, quartiles | 8 | A 100 that dragged the average / Same average, opposite class mood | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Probability distributions — binomial, Poisson, normal | 9 | The Poisson forecast of a call center / Lining up in a bell curve | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Correlation and covariance — how much things move together | 8 | Ice cream and sharks / The trap of r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Calculus basics — limits, derivatives, integrals | 9 | A diet that shrinks h / The chain-rule train | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Assistant Haru | Partial derivatives and gradients — slopes in many directions | 8 | The downhill plan in fog / y freezes for a moment! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruit Fly Researcher | Optimization — gradient descent and learning rate | 8 | The rollercoaster of learning rate 1.1 / The snail of α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doctor | Eigenvalues, eigenvectors and PCA — finding the principal axes of data | 8 | The stubborn arrow / A flattened point cloud | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Summary — formula reference and worked examples | 11 | The tug-of-war between the three X's formulas / The ReLU gatekeeper | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (route guide) | Contents · reference search · where to start | 125 | — | — |
| — | `practice/index.html` | Four | Final chapter · Practice room (`#shop` `#clinic` `#train` `#compress`, 12 missions) | — | — | — |

## Folders
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Rebuild: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Checks: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Copyright
The source material is the lab's math notebook infographics (MATH-01 to 15). The character names, settings, and artwork belong to the copyright holder, Ahn Sangsun, and may not be used without permission. The numeric examples are for illustration only and are not a basis for medical, business, or investment decisions.

---

<a id="zh"></a>

# 数学图鉴 — 人工智能的数学基础

这是一本可以按词查阅的图鉴，收录了人工智能用到的数学，共**十五章、125 个条目**。以研究所数学笔记信息图 **MATH-01 ~ MATH-15** 全部为基础，每章由研究所成员（博士·Haru·果蝇·算盘宝·西娅·茉雅·X1·X2·X3）轮流讲解。结构与难度以姊妹篇 [坐标入门](https://adminmrobo.github.io/hello_space_lab/index.html) 为范本，写成高中一年级数学即可开始的样子。

- 网站：https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html
- 文 · 安相善（(株)M-Robo 代表）· [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 想先用故事了解基础内容：[人工智能的数学 — 用数字装下，一次求解](https://adminmrobo.github.io/math_for_ai_lab/)（在目录中由助理 Haru 推荐）

## 语言

本系列有韩语原文和六个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，就会切换到该语言版本。若以译本地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## 每章包含的内容
1. 讲解角色的情境提问与「给初次来访者的 — 三行」
2. **图鉴条目** — 原始幻灯片的方框一个不落：用话说 · 用数字试一次 · 用中学数学看 · 在 AI 里怎么用 · （可折叠的）公式
3. **两幅微笑画**（16 位像素风，目前为临时画作 — `docs/IMAGE_PROMPTS.md`）
4. **实验室** — 一个可亲手拨动的计算器·图表，为什么是这个方法 / Haru 的公式框，博士的定理
5. **AI 判断角** — 从算盘宝草率的答案中找出错误，确认小测验
6. **Colab 实习室** — ① 生成式 AI 实习提示词（可复制）② 实际实现代码（在 Colab 中打开，.py/.ipynb）③ 运行结果 ④ 对比作业
7. 总结 · 术语卡片 · 与原始资料不同之处 · 局限 · 知识索引（#kg）·本体论打包（#export）

## 十五章
| 原始资料 | 文件 | 导览 | 标题 | 条目 | 微笑画 | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | 博士 | 数学基础 — 变量·式·函数 | 8 | 变量的衣柜，常数的固执 / 坏掉的自动售货机不是函数 | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | 助理 Haru | 线性代数基础 — 标量·向量·矩阵 | 9 | 被转置的 X2 / 单位矩阵是镜子 | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | 助理 果蝇 | 向量运算 — 加法·内积·长度·夹角 | 8 | 夹角 90° 的冷战 / 长度大赛 | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | 助理 算盘宝 | 矩阵运算 — 乘法·转置·逆矩阵 | 8 | AB ≠ BA 风波 / 行列式为 0 的诅咒 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | 西娅 | 线性方程组 — Ax = b 与线性回归 | 7 | 平行线的单相思 / 双胞胎方程 | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | 概率基础 — 事件·加法·乘法 | 8 | 连续三次奇数的事件 / 数了两次的 2 点 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | 茉雅 | 条件概率与贝叶斯 — 用新信息修正信念 | 8 | 99% 检验的背叛 / 靠证据成长的信念 | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | 统计基础 — 平均·方差·四分位 | 8 | 被 100 分拉高的平均 / 平均相同，班级气氛却截然相反 | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | 概率分布 — 二项·泊松·正态 | 9 | 呼叫中心的泊松预言 / 钟形排队 | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | 西娅 | 相关与协方差 — 一起变动的程度 | 8 | 冰淇淋与鲨鱼 / r = 0 的陷阱 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | 助理 算盘宝 | 微积分基础 — 极限·导数·积分 | 9 | 缩小 h 的减肥法 / 链式法则火车 | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | 助理 Haru | 偏导数与梯度 — 多个方向的斜率 | 8 | 雾中下山行动 / y 暂时冻结！ | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | 助理 果蝇 | 优化 — 梯度下降与学习率 | 8 | 学习率 1.1 的过山车 / α = 0.0001 的蜗牛 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | 博士 | 特征值·特征向量与 PCA — 找出数据的主轴 | 8 | 固执的箭头 / 被压扁的点云 | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | 总复习 — 公式图鉴与实战示例 | 11 | X 三人组的公式拉锯 / ReLU 门卫 | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru（导览） | 目录 · 图鉴检索 · 先看哪里 | 125 | — | — |
| — | `practice/index.html` | 四 | 最后一章 · 实战练习场（`#shop` `#clinic` `#train` `#compress`，共12个任务） | — | — | — |

## 文件夹
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

重新生成：`python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
检查：`python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 版权
原始资料为研究所数学笔记信息图（MATH-01~15）。角色名称、设定和插图未经版权所有者安尚善的许可不得使用。数字示例仅供说明，不作为医疗、经营或投资判断的依据。

---

<a id="ja"></a>

# 数理図鑑 — AIのための数理的基礎

Ein Lexikon, in dem man die Mathematik nachschlagen kann, die in der KI verwendet wird — **fünfzehn Kapitel, 125 Einträge**. Es beruht auf der gesamten Laborquellnotiz **MATH-01 bis MATH-15**, und in jedem Kapitel führt das Laborteam (Dr., Haru, Fruchtfliege, Abacus, Sia, Moa, X1, X2, X3) reihum. Aufbau und Schwierigkeitsgrad orientieren sich am Schwesterprojekt [Erster Schritt zu Koordinaten](https://adminmrobo.github.io/hello_space_lab/index.html) und sind so geschrieben, dass man mit Mathematik aus der ersten Klasse der Oberstufe beginnen kann.

- Website: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html
- Text · Ahn Sangsun (Geschäftsführer der M-Robo GmbH) · [Über die Autorin bzw. den Autor](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Wenn Sie die Grundlagen zuerst als Geschichte sehen möchten: [Mathematik für KI — Mit Zahlen festhalten, in einem Zug lösen](https://adminmrobo.github.io/math_for_ai_lab/) (im Inhalt von Assistentin Haru empfohlen)

## Sprache

Diese Reihe ist im koreanischen Original und in sechs Fremdsprachfassungen verfügbar.

- Auswahl: Im Sprachauswahlfeld oben im Menü oder im 🌐-Banner unten rechts wählen. Die gewählte Sprache wird im Browser gespeichert.
- Automatischer Wechsel: Wer die koreanische Seite zum ersten Mal aufruft und dessen Browsersprache unterstützt wird, wird in die Sprachfassung umgeleitet. Wer über eine Übersetzungsadresse kommt, bleibt dort.
- Mit `?lang=en` am Ende der Adresse öffnet sich die Seite direkt in dieser Sprache.
- Dateien der Sprachfassungen haben das Muster `Name.Sprachcode.html`.

<!-- i18n:langtable -->
| Sprache | Dateiname | Direkt ansehen |
|---|---|---|
| 한국어 | `index.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Direkt ansehen](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Was in jedem Kapitel steckt
1. Die Situationsfrage der führenden Figur und „Für Neulinge — 3 Zeilen“
2. **Lexikoneinträge** — alle Kästen der Quellfolien ohne Auslassung: zuerst mit Worten · einmal mit Zahlen durchrechnen · aus Sicht der Schulmathematik · in der KI · (einklappbare) Formel
3. **Zwei lächelnde Bilder** (16-Bit-Pixelstil, derzeit Platzhalterbilder — `docs/IMAGE_PROMPTS.md`)
4. **Experimentierlabor** — ein Rechner oder Diagramm zum direkten Bewegen, warum diese Methode / Harus Formelkasten, Dr.s Lehrsatz
5. **KI-Urteilsecke** — Fehlerfindung in den voreiligen Antworten von Abacus, Kontrollquiz
6. **Colab-Übungsraum** — ① Übungs-Prompt für generative KI (zum Kopieren) ② tatsächlich lauffähiger Code (in Colab öffnen, .py/.ipynb) ③ Ausgabe ④ Vergleichsauftrag
7. Zusammenfassung · Begriffskarten · Abweichungen von der Quelle · Grenzen · Wissensindex (#kg) · Ontologie-Paket (#export)

## Fünfzehn Kapitel
| Quelle | ファイル | Führung | Titel | Einträge | Lächelnde Bilder | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Dr. | Grundlagen der Mathematik — Variablen, Terme, Funktionen | 8 | Der Kleiderschrank der Variablen, der Eigensinn der Konstanten / Ein kaputter Automat ist keine Funktion | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Haru | Grundlagen der linearen Algebra — Skalare, Vektoren, Matrizen | 9 | Das transponierte X2 / Die Einheitsmatrix ist ein Spiegel | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Fruchtfliege | Vektoroperationen — Addition, inneres Produkt, Länge, Winkel | 8 | Der Kälte-Krieg bei 90° / Der Wettbewerb um die Länge | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Abacus | Matrixoperationen — Multiplikation, Transposition, Inverse | 8 | Das AB ≠ BA-Durcheinander / Der Fluch der Determinante 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Lineare Gleichungssysteme — Ax = b und lineare Regression | 7 | Die einseitige Liebe der Parallelen / Zwillingsgleichungen | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Grundlagen der Wahrscheinlichkeit — Ereignisse, Addition, Multiplikation | 8 | Dreimal hintereinander ungerade / Die zweimal gezählte 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Bedingte Wahrscheinlichkeit und Bayes — Überzeugungen, die sich mit neuer Information ändern | 8 | Der Verrat des 99-%-Tests / Eine Überzeugung, die von Belegen lebt | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Grundlagen der Statistik — Mittelwert, Varianz, Quartile | 8 | Die 100 Punkte, die den Schnitt verzerren / Gleicher Schnitt, gegensätzliche Stimmung in der Klasse | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Wahrscheinlichkeitsverteilungen — Binomial, Poisson, Normal | 9 | Die Poisson-Prophezeiung des Callcenters / Die glockenförmige Warteschlange | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Korrelation und Kovarianz — wie stark Größen gemeinsam schwanken | 8 | Eiscreme und Haie / Die Falle von r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Abacus | Grundlagen der Analysis — Grenzwert, Ableitung, Integral | 9 | Diät mit kleiner werdendem h / Die Kettenregel als Zug | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Haru | Partielle Ableitungen und Gradient — Steigungen in mehreren Richtungen | 8 | Der Abstieg im Nebel / y friert kurz ein! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Fruchtfliege | Optimierung — Gradientenabstieg und Lernrate | 8 | Die Achterbahn bei Lernrate 1,1 / Die Schnecke bei α = 0,0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Dr. | Eigenwerte, Eigenvektoren und PCA — die Hauptachsen der Daten finden | 8 | Der eigensinnige Pfeil / Die plattgedrückte Punktwolke | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Gesamtübersicht — Formelreferenz und praktische Beispiele | 11 | Das Seilziehen der X-Trio-Formeln / Der ReLU-Türsteher | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (Wegweiser) | Inhalt · Lexikonsuche · Zuerst hier lesen | 125 | — | — |
| — | `practice/index.html` | Sechs | 最終章 · 実践練習場（`#shop` `#clinic` `#train` `#compress`、ミッション12個） | — | — | — |

## フォルダ
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

作り直し: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
検査: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## 著作権
原資料は研究所の数学ノートのインフォグラフィック（MATH-01〜15）です。キャラクターの名前・設定・絵は著作権者のアン・サンソン（Ahn Sangsun）の許可なく使用できません。数値例は説明用であり、医療・経営・投資の判断の根拠ではありません。

---

<a id="uz"></a>

# Matematik lugʻat — Sun'iy intellekt uchun matematik asoslar

Sun'iy intellektda ishlatiladigan matematikani **oʻn besh bob, 125 ta modda**da qidirib koʻradigan lugʻat. Tadqiqot laboratoriyasining matematik daftar infografikasi **MATH-01 ~ MATH-15** toʻliq asos qilingan; har bobda tadqiqot xodimlari (Doktor, Haru, pashsha, AbaBot, Sena, Moa, X1, X2, X3) navbatma-navbat tushuntiradi. Tuzilishi va darajasi qoʻshni [Koordinatalar birinchi qadami](https://adminmrobo.github.io/hello_space_lab/index.html) seriyasidan namuna olingan, 9-sinf algebra bilan boshlash mumkin qilib yozilgan.

- Sayt: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Asosiy mazmunni avval hikoya shaklida koʻrish uchun: [Sun'iy intellekt uchun matematika — soʻzlar bilan jamlab, bir zarbda yechish](https://adminmrobo.github.io/math_for_ai_lab/) (mundarijada Yordamchi Haru tavsiya qiladi)

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nashrda koʻriladi.

- Tanlash: sahifa yuqori menyusidagi 🌐 til tanlash ro'yxati yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Hoziroq ko‘rish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Har bobda nimalar bor
1. Yoʻriqnoma xodimining vaziyat savoli va «Birinchi marta kelganlarga — 3 qator»
2. **Lugʻat moddalari** — asl slaydlardagi hech bir qutini tashlamasdan: avval soʻz bilan · sonda bir marta sinab koʻring · maktab matematikasi bilan · AIda · (yigʻiladigan) formula
3. **Kulgili rasm 2 ta** (16 bitli piksel uslubi, hozircha vaqtinchalik rasm — `docs/IMAGE_PROMPTS.md`)
4. **Tajriba stendi** — oʻzingiz harakatlantiradigan hisoblagich yoki grafik 1 ta, nega bu usul / Haruning formula qutisi, Doktorning teoremasi
5. **AI hukm burchagi** — AbaBotning shoshqaloq javobidagi xatoni topish, tekshiruv savollari
6. **Colab mashgʻulot xonasi** — ① generativ AI uchun mashq soʻrovi (nusxalash) ② amaldagi kod (Colabda ochish, .py/.ipynb) ③ bajarish natijasi ④ solishtirish vazifasi
7. Xulosa · tushunchalar kartochkasi · asl nusxadan farq · cheklov · bilimlar indeksi (#kg) · ontologiya toʻplami (#export)

## Oʻn besh bob
| Asl nusxa | Fayllar | Yoʻriqnoma | Sarlavha | Moddalar | Kulgili rasm | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Doktor | Matematik asoslar — oʻzgaruvchi, ifoda, funksiya | 8 | Oʻzgaruvchilar javonchasi va doimiylarning qaysarligi / Buzilgan avtomat funksiya emas | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Yordamchi Haru | Chiziqli algebra asoslari — skalyar, vektor, matritsa | 9 | Transpozitsiya qilingan X2 / Birlik matritsa — ko'zgu | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Yordamchi pashsha | Vektor amallari — qoʻshish, ichki koʻpaytma, uzunlik, burchak | 8 | 90° burchakdagi sovuq urush / Uzunlik tanlovi | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | AbaBot | Matritsa amallari — koʻpaytma, transpozitsiya, teskari matritsa | 8 | AB ≠ BA janjali / Determinant 0 la'nati | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sena | Chiziqli tenglamalar sistemasi — Ax = b va chiziqli regressiya | 7 | Parallel chiziqlarning yashirin muhabbati / Egizak tenglamalar | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Ehtimollik asoslari — hodisa, qoʻshish, koʻpaytma | 8 | Uch marta ketma-ket toq hodisa / Ikki marta sanalgan 2-raqam | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Shartli ehtimollik va Bayes — yangi maʼlumot bilan tuzatiladigan ishonch | 8 | 99% tekshiruvning xiyonati / Dalil bilan oʻsadigan ishonch | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Statistika asoslari — oʻrtacha, dispersiya, kvartil | 8 | Oʻrtachani tortib ketgan 100 ball / Oʻrtacha bir xil, sinf ruhi aksincha | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Ehtimollik taqsimotlari — binomial, Puasson, normal | 9 | Call-markazning Puasson bashorati / Qoʻngʻiroq shaklidagi navbat | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sena | Korrelyatsiya va kovariatsiya — birgalikda oʻzgarish darajasi | 8 | Muz krem va akula / r = 0 tuzogʻi | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | AbaBot | Differensial hisob asoslari — limit, hosila, integral | 9 | h ni kamaytirish diyeti / Zanjir qoidasi poyezdi | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Yordamchi Haru | Xususiy hosila va gradient — bir necha yoʻnalishdagi qiyalik | 8 | Tuman ichida pastga tushish / y bir zumga muz! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Yordamchi pashsha | Optimallashtirish — gradient tushishi va oʻrganish tezligi | 8 | Oʻrganish tezligi 1.1 bilan rollercoaster / α = 0.0001 salyangoz | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Doktor | Xos qiymatlar, xos vektorlar va PCA — maʼlumotning asosiy oʻqini topish | 8 | Qaysar strelka / Yassilashgan nuqtalar buluti | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Umumiy takror — formulalar lugʻati va amaliy misollar | 11 | X uchligining formula tortishuvi / ReLU darvozabon | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (yoʻl boshlovchi) | Mundarija · lugʻatdan qidirish · avval qarash joylari | 125 | — | — |
| — | `practice/index.html` | toʻrt | Oxirgi bob · Amaliy mashq zali (`#shop` `#clinic` `#train` `#compress`, 12 ta topshiriq) | — | — | — |

## Papka
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Qayta yaratish: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Tekshiruv: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Mualliflik huquqi
Manba ma'lumotlari — tadqiqot laboratoriyasining matematik eslatma infografikasi (MATH-01~15). Personajlar nomi, sozlamalari va rasmlari huquq egasi Ahn Sangsun ruxsatisiz ishlatilishi mumkin emas. Raqamli misollar tushuntirish uchun berilgan va tibbiy, tijorat yoki investitsiya qarorlari uchun asos bo'lmaydi.

---

<a id="ru"></a>

# Каталог математики — математическая основа искусственного интеллекта

Справочник математики, которая используется в ИИ: **пятнадцать глав, 125 статей**. Основан на **MATH-01 ~ MATH-15** — всех инфографиках математического конспекта лаборатории. В каждой главе сотрудники (Доктор, Хару, Дрозофила, АбаБот, Сия, Моа, X1, X2, X3) ведут по очереди. Структура и уровень сложности взяты с сестринской серии [«Координаты: первый шаг»](https://adminmrobo.github.io/hello_space_lab/index.html), написано так, чтобы можно было начать с курса алгебры 9 класса.

- Сайт: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html
- Текст · Ан Сангсун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Чтобы сначала увидеть базу в виде истории: [Математика для ИИ — сохраняем числа и решаем за один раз](https://adminmrobo.github.io/math_for_ai_lab/) (в содержании рекомендует ассистент Хару)

## Язык

Эта серия доступна на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Что есть в каждой главе
1. Вопрос ведущего из ситуации и «Для тех, кто впервые — 3 строки»
2. **Статьи справочника** — все блоки исходного слайда без пропусков: сначала словами · один раз числами · школьная математика · ИИ · (свёрнутые) формулы
3. **Две смешные картинки** (пиксель-арт 16 бит; пока временные — `docs/IMAGE_PROMPTS.md`)
4. **Лаборатория** — калькулятор или график, который двигается; зачем этот метод / формула Хару; вывод Доктора
5. **Угол «Суждение ИИ»** — ищем ошибку в поспешном ответе АбаБота, квиз для проверки
6. **Комната Colab** — ① промпт для генеративного ИИ (копировать) ② реализованный код (открыть в Colab, .py/.ipynb) ③ результат запуска ④ задание на сравнение
7. Итоги · карточки терминов · где написано иначе, чем в исходнике · ограничения · указатель знаний (#kg) · пакет онтологии (#export)

## пятнадцать глав
| исходник | Файлы | ведущий | название | статьи | смешные картинки | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Доцент | Основы математики — переменные, выражения, функции | 8 | Шкаф переменных и упрямство констант / Сломанный автомат не функция | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Ассистент Хару | Основы линейной алгебры — скаляры, векторы, матрицы | 9 | X2, которую транспонировали / Единичная матрица — зеркало | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Исследователь-дрозофила | Векторные операции — сложение, скалярное произведение, длина, угол | 8 | Холодная война на угле 90° / Соревнование по длине | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | АбаБот | Матричные операции — умножение, транспонирование, обратная матрица | 8 | Скандал из-за AB ≠ BA / Проклятие нулевого определителя | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Сия | Системы линейных уравнений — Ax = b и линейная регрессия | 7 | Безнадёжная любовь параллельных прямых / Близнецы-уравнения | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Основы вероятности — события, сложение, умножение | 8 | Три нечётных подряд / Считали дважды — двойка | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Моа | Условная вероятность и Байес — убеждения, которые меняют новые сведения | 8 | Предательство теста 99% / Вера, которая растёт на доказательствах | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Основы статистики — среднее, дисперсия, квартили | 8 | Средний балл тянут 100 баллов / среднее одинаковое, а настроение в классе совершенно противоположное | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Распределения вероятностей — биномиальное, Пуассона, нормальное | 9 | Предсказание колл-центра по Пуассону / Очередь в колокольчатой форме | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Сия | Корреляция и ковариация — степень совместного движения | 8 | Мороженое и акулы / Ловушка r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | АбаБот | Основы анализа — предел, производная, интеграл | 9 | Диета с уменьшением h / Поезд цепного правила | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Ассистент Хару | Частные производные и градиент — наклоны по нескольким направлениям | 8 | Операция «спуск в тумане» / y на время замерзает! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Исследователь-дрозофила | Оптимизация — градиентный спуск и скорость обучения | 8 | Американские горки при скорости 1.1 / Улитка при α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Доцент | Собственные значения, собственные векторы и PCA — поиск главных осей данных | 8 | Упрямая стрелка / Сплющенное облако точек | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Итоги — справочник формул и практические примеры | 11 | Спор о формулах трёх X / Привратник ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Хару (путеводитель) | Содержание · поиск по справочнику · с чего начать | 125 | — | — |
| — | `practice/index.html` | шесть | Последняя глава · Практический полигон (`#shop` `#clinic` `#train` `#compress`, 12 миссий) | — | — | — |

## Папки
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Пересборка: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Проверка: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Авторское право
Исходные данные — инфографика математических заметок лаборатории (MATH-01~15). Имена персонажей, настройки и изображения не могут использоваться без разрешения правообладателя Ahn Sangsun. Числовые примеры приведены для пояснения и не являются основанием для медицинских, управленческих или инвестиционных решений.

---

<a id="vi"></a>

# Sổ tay toán — Nền tảng toán học cho trí tuệ nhân tạo

Đây là từ điển để tra cứu **mười lăm chương, 125 mục** toán học dùng trong trí tuệ nhân tạo. Dựa trên toàn bộ infographic sổ tay toán của phòng nghiên cứu **MATH-01 ~ MATH-15**, mỗi chương được các thành viên phòng nghiên cứu (tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·X1·X2·X3) thay nhau hướng dẫn. Cấu trúc và độ khó lấy [Bước đi đầu tiên với tọa độ](https://adminmrobo.github.io/hello_space_lab/index.html) làm mẫu, được viết để bắt đầu từ toán lớp 10.

- Trang: https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html
- Văn bản · An Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Nếu muốn xem nội dung nền tảng dưới dạng câu chuyện trước: [Toán cho trí tuệ nhân tạo — gói dữ liệu, giải một lần](https://adminmrobo.github.io/math_for_ai_lab/) (trợ lý Haru đã giới thiệu trong mục lục)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/math_basic_for_ai_dictionary/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì có trong mỗi chương
1. Câu hỏi tình huống của người hướng dẫn và "Gửi người mới — 3 dòng"
2. **Mục từ điển** — không bỏ sót hộp nào trong slide gốc: bằng lời trước · thử bằng số một lần · nhìn bằng toán phổ thông · trong AI · công thức (gấp lại)
3. **Hai tranh vui** (phong cách pixel 16-bit, hiện là tranh tạm — `docs/IMAGE_PROMPTS.md`)
4. **Phòng thí nghiệm** — một máy tính·đồ thị tương tác, tại sao phương pháp này / hộp công thức của Haru, định lý của tiến sĩ
5. **Góc phán đoán AI** — tìm chỗ sai trong câu trả lời vội vàng của AbaBot, quiz kiểm tra
6. **Phòng thực hành Colab** — ① prompt thực hành AI tạo sinh (sao chép) ② mã triển khai thực tế (mở trên Colab, .py/.ipynb) ③ kết quả chạy ④ bài tập so sánh
7. Tóm tắt · thẻ thuật ngữ · chỗ viết khác bản gốc · giới hạn · chỉ mục tri thức (#kg)·gói ontology (#export)

## Mười lăm chương
| Bản gốc | Tệp | Hướng dẫn | Tiêu đề | Mục | Tranh vui | Colab |
|---|---|---|---|---|---|---|
| MATH-01 | `01_math_basics.html` | Tiến sĩ | Nền tảng toán — biến·biểu thức·hàm | 8 | Tủ quần áo của biến, sự cố chấp của hằng / Máy bán hàng hỏng không phải là hàm | `colab/ch01_math_basics.ipynb` |
| MATH-02 | `02_linear_algebra.html` | Trợ lý Haru | Nền tảng đại số tuyến tính — vô hướng·vector·ma trận | 9 | X2 bị chuyển vị / ma trận đơn vị là cái gương | `colab/ch02_linear_algebra.ipynb` |
| MATH-03 | `03_vector_ops.html` | Trợ lý Ruồi giấm | Phép toán vector — cộng·tích vô hướng·độ dài·góc | 8 | Chiến tranh lạnh ở góc 90° / cuộc thi khoe độ dài | `colab/ch03_vector_ops.ipynb` |
| MATH-04 | `04_matrix_ops.html` | Trợ lý AbaBot | Phép toán ma trận — nhân·chuyển vị·nghịch đảo | 8 | Vụ AB ≠ BA / lời nguyền định thức 0 | `colab/ch04_matrix_ops.ipynb` |
| MATH-05 | `05_linear_systems.html` | Sia | Hệ phương trình tuyến tính — Ax = b và hồi quy tuyến tính | 7 | Tình yêu đơn phương của hai đường song song / hai phương trình sinh đôi | `colab/ch05_linear_systems.ipynb` |
| MATH-06 | `06_probability.html` | X1 | Nền tảng xác suất — biến cố·cộng·nhân | 8 | Biến cố lẻ ba lần liên tiếp / đếm hai lần mặt 2 | `colab/ch06_probability.ipynb` |
| MATH-07 | `07_bayes.html` | Moa | Xác suất có điều kiện và Bayes — niềm tin được sửa bởi thông tin mới | 8 | Phản bội của xét nghiệm 99% / niềm tin lớn lên nhờ bằng chứng | `colab/ch07_bayes.ipynb` |
| MATH-08 | `08_statistics.html` | X2 | Nền tảng thống kê — trung bình·phương sai·tứ phân vị | 8 | Điểm 100 kéo trung bình lên / trung bình bằng nhau mà không khí lớp hoàn toàn ngược | `colab/ch08_statistics.ipynb` |
| MATH-09 | `09_distributions.html` | X3 | Phân phối xác suất — nhị thức·Poisson·chuẩn | 9 | Dự báo Poisson của tổng đài / hàng xếp theo hình chuông | `colab/ch09_distributions.ipynb` |
| MATH-10 | `10_correlation.html` | Sia | Tương quan và hiệp phương sai — mức độ cùng biến thiên | 8 | Kem và cá mập / cái bẫy của r = 0 | `colab/ch10_correlation.ipynb` |
| MATH-11 | `11_calculus.html` | Trợ lý AbaBot | Nền tảng vi tích phân — giới hạn·đạo hàm·tích phân | 9 | Ăn kiêng bằng cách giảm h / đoàn tàu quy tắc dây chuyền | `colab/ch11_calculus.ipynb` |
| MATH-12 | `12_gradient.html` | Trợ lý Haru | Đạo hàm riêng và gradient — độ dốc theo nhiều hướng | 8 | Chiến dịch xuống núi trong sương mù / y đóng băng tạm thời! | `colab/ch12_gradient.ipynb` |
| MATH-13 | `13_optimization.html` | Trợ lý Ruồi giấm | Tối ưu — hạ gradient và tốc độ học | 8 | Tàu lượn của tốc độ học 1.1 / con sên của α = 0.0001 | `colab/ch13_optimization.ipynb` |
| MATH-14 | `14_eigen_pca.html` | Tiến sĩ | Trị riêng·vector riêng và PCA — tìm trục chính của dữ liệu | 8 | Mũi tên cố chấp / đám mây điểm bị dẹt | `colab/ch14_eigen_pca.ipynb` |
| MATH-15 | `15_quick_revision.html` | X3 | Tổng kết — bảng công thức và ví dụ thực hành | 11 | Cuộc giằng co công thức của bộ ba X / cửa ReLU | `colab/ch15_quick_revision.ipynb` |
| — | `index.html` | Haru (hướng dẫn) | Mục lục · tra cứu từ điển · nên xem trước | 125 | — | — |
| — | `practice/index.html` | Bốn | Trang cuối · Phòng luyện tập thực hành (`#shop` `#clinic` `#train` `#compress`, 12 nhiệm vụ) | — | — | — |

## Thư mục
```
.
├─ index.html · 01~15_*.html · practice/index.html   완성 페이지 (build/에서 만듦)
├─ build/
│  ├─ content/ch01.py ~ ch15.py   장마다 항목·대사·실험·그림 장면·퀴즈·프롬프트·코드 (내용의 원본)
│  ├─ gen.py                      같은 틀로 *.src.html 생성 + colab/*.ipynb, code/colab_py/*.py 생성
│  ├─ index_page.py · practice_page.py   목차(도감 검색)·실전 연습장
│  ├─ mathlab.js                  실험실 15종 + 계산 모듈(ML.calc) + 공식 도감 54개
│  ├─ kg_defs.py                  지식 색인·서지 → build/kg/
│  ├─ common.css · common.js · sprites96.js · kgx.js · backbone.json   공용 디자인·캐릭터 팩·색인 모듈 (hello_space_lab에서)
│  └─ build.js                    조립
├─ art/chapter_covers.py         장 표지 15장 = 승인된 Genspark 목차 표지(img/source/) + 칠판 식 교체 + 안내 담당 조명
├─ art/scenes.py · covers.py      임시 그림용 픽셀 장면 엔진(img/received.json에 적힌 그림은 덮어쓰지 않음) (표지: 식구 아홉 명이 모두 모이고 안내 담당이 맨 앞, 480×270 ×4, 웃는 그림 600×400 ×2, 무손실 WebP)
├─ colab/                         코랩 노트북 15개
├─ code/
│  ├─ colab_py/                   같은 코드의 .py
│  ├─ outputs/                    코드를 실제로 돌린 출력 (페이지 「실행하면 이렇게 나옵니다」)
│  ├─ run_colab.py                15개 코드 실제 실행 검사
│  ├─ check_numbers.py            예시 숫자 55개 + 실험실 계산 14개 검산
│  ├─ check_missions.py           실전 연습장 미션 12개 판정 검사(조작 전 통과 0)
│  ├─ check_browser.py            390·1280px 가로 넘침·콘솔 오류·빈 그림 검사
│  ├─ check_links.py · check_words.sh   내부 링크·금지 단어 검사
│  └─ make_docs.py · shot.py
├─ docs/PLAN.md · IMAGE_PROMPTS.md · AHNBOAT_CARD.md · genspark/(GENSPARK_PROMPTS.md · refs.zip, 48장 요청 꾸러미)
└─ img/  표지 17장, toon/ 웃는 그림 30장, og/ 공유 미리보기 960×540
```

Dựng lại: `python3 code/run_colab.py && python3 build/gen.py && python3 build/gen.py index practice && python3 build/kg_defs.py && python3 art/scenes.py && node build/build.js`
Kiểm tra: `python3 code/check_numbers.py && python3 code/check_missions.py && python3 code/check_browser.py && python3 code/check_links.py && sh code/check_words.sh`

## Bản quyền
Dữ liệu gốc là infographic ghi chú toán của Viện nghiên cứu (MATH-01~15). Tên nhân vật, thiết lập và hình vẽ thuộc bản quyền của tác giả Ahn Sangsun, không được sử dụng khi chưa có sự cho phép. Các ví dụ số chỉ nhằm mục đích giải thích và không phải là căn cứ cho quyết định y tế, kinh doanh hay đầu tư.
