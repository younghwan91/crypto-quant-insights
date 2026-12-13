# 소개(런치) 계획

> **보류 (2026-12-14):** 감사([audit-2026-12.md](audit-2026-12.md)) 결과 001–004를 철회하고 나머지 대부분을 정정했다. 아래 계획과 [초안](launch/drafts.md)은 감사 전 숫자를 담고 있어 이대로는 쓰지 않는다. 다시 소개할지는 따로 정한다.

이 레포는 완성된 기록이다. 새 실험이나 컴퓨팅 자원 없이, 지금 있는 교훈 14개를 한 번 제대로 소개하는 것이 목표다.

- **완료 기준:** r/algotrading 글 1개와 HN 링크 1개를 올리고, 첫날 댓글에 답한다.
- **근거:** 2026-12-14 전문가 에이전트 4명이 공개 레포 26개를 채점했다. 이 레포는 공개 레포 중 천장이 가장 높았다(평균 52.8점, 트렌드 분석가 61점). 영어라 전 세계 독자가 대상이고, 설치 없이 읽기만 하면 가치가 보이기 때문이다.

## 할 일

### 1. 레포 마무리

- [x] README `Caveats` 에 한 줄을 추가한다: 기록용 레포이고 추가 실험 계획은 없다는 내용. 소개 뒤 "이건 돌려 봤냐"는 질문에 기대치를 미리 맞춰 둔다.
- [x] About topics(`algorithmic-trading`, `backtesting`, `crypto`, `quant` 등 14개). 이미 달려 있다.
- [x] 첫 화면 차트(post 011)가 GitHub 다크 모드와 모바일에서 잘 보이는지 확인한다. 불투명한 어두운 배경이라 두 테마 모두 괜찮다. 다만 390px 폭에서는 막대 숫자가 3~4px로 줄어 읽히지 않고, `Break-even` 글자가 막대와 겹친다.
- [x] README 히어로용 세로형(모바일) 차트를 만들고 `Break-even` 글자 겹침을 고친다. Reddit·HN 유입은 대부분 휴대폰이다.
- [x] 소셜 미리보기 이미지(1280×640)를 만든다. 파일은 `insights/post_011/post_011_social_preview.png`. 업로드는 API가 없어 사용자가 Settings → Social preview 에서 한다.
- [x] 게시 초안(r/algotrading 본문, HN 제목, X 스레드)을 [`docs/launch/drafts.md`](launch/drafts.md) 에 둔다.
- [x] `release/0.1.0` 으로 `main` 에 반영하고 `v0.1.0` 태그를 단다. 방문자는 기본 브랜치 `main` 을 본다.

### 2. r/algotrading 텍스트 글 (메인)

링크만 올린 글은 홍보로 보고 지워지기 쉽다. 본문에 내용을 직접 쓰고 레포 링크는 끝에 단다.

- [ ] 제목 후보
  - `14 things I learned validating a Binance futures system — most of what looked good didn't survive out-of-sample`
  - `0 of 7 in-sample-optimized variants kept their edge out-of-sample: notes from validating a crypto futures system`
- [ ] 본문 구성
  1. 한두 문장 배경: Binance USDT-M 선물 시스템을 6년치 데이터로 검증한 기록이다. 실적 자랑이 아니다.
  2. 가장 강한 차트 1장: post 011, IS PF 2.16 → OOS 1.38.
  3. 교훈 3~4개를 숫자와 함께 쓴다. 추천은 11(IS/OOS 붕괴), 12(132개 설정 중 매년 수익은 1개), 14(백테스트 +$125 대 라이브 -$33), 1(3년 백테스트가 폭락을 숨김).
  4. 나머지 교훈과 차트 스크립트는 레포에 있다는 링크 한 줄.
  5. 투자 조언이 아니라는 한 줄.
- [ ] 미국 평일 오전(한국 시간 밤 10시~자정)에 올린다.
- [ ] 첫 몇 시간 동안 댓글에 답한다. 새 실험을 약속하지 않고, 이미 있는 글이나 데이터로 답한다.

### 3. Hacker News 링크 (r/algotrading 반응이 괜찮으면 같은 주에)

- [ ] `Show HN` 이 아니라 일반 링크로 올린다. Show HN 은 직접 써 볼 수 있는 도구에만 쓰는 형식이다.
- [ ] 링크 대상은 post 011 글 하나다. 레포 전체가 아니다.
- [ ] 제목 예: `In-sample profit factor 2.16, out-of-sample 1.38: 0 of 7 variants passed`

### 4. X 스레드 (선택)

- [ ] 차트 1장, 교훈 3개, 레포 링크. 팔로워가 적으면 효과가 작으니 우선순위는 가장 낮다.

## 하지 않을 것

- **r/quant 에는 올리지 않는다.** 홍보성 글을 엄격하게 지운다.
- **스타를 사거나 품앗이하지 않는다.** GitHub 약관 위반이다.
- **소개를 위해 새 실험을 돌리지 않는다.** 교훈을 하나 더 쓰고 싶으면 이미 돌려 둔 quantbox 결과에서 뽑는다.

## 기록

| 날짜 | 채널 | 링크 | 결과(스타·댓글) |
|---|---|---|---|
| | | | |
