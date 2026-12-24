<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/brand/wordmark-dark.svg">
  <img alt="crypto-quant-insights" src="docs/images/brand/wordmark-light.svg" width="353" height="52">
</picture>

# crypto-quant-insights

**바이낸스 USDT-M 선물 시스템을 검증하며 얻은 14가지 차트 기반 교훈입니다. 2026년 12월 감사에서 4편을 철회했고 나머지 10편에 정정을 붙였습니다.**

오픈소스 시스템 [quantbox](https://github.com/younghwan91/quantbox)에서 측정한 검증 방법론과 분석 기록이며, 투자 실적이나 투자 조언이 아닙니다.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

[14가지 교훈](#14가지-교훈) · [빠른 시작](#빠른-시작) · [포스트 목록](#포스트-목록) · [주의사항](#주의사항) · [English](README.md)

</div>

<p align="center"><a href="insights/post_011/post_011_is_oos_divergence.md"><img alt="IS 수익 팩터 2.16~3.51 대 OOS 1.38~1.58, 7개 변형" src="insights/post_011/post_011_hero.png" width="100%"></a></p>

<p align="center"><sub>전체 기간 탐색에서 고른 7개 후보를 연도로 나눠 다시 채점한 결과, 후반부에 IS 수익 팩터의 85%를 유지한 후보는 없었습니다 (포스트 011).</sub></p>

> [!IMPORTANT]
> **2026년 12월 감사.** 연구 기록과 다시 대조한 결과, 001–004는 4h 룩어헤드 버그에 기반해 철회했고 006·010도 같은 버그의 영향을 받았습니다. 005·007·008·012는 거래 수가 많을수록 유리해지는 수익 지표에 기반했습니다. 005·007·008·009·012는 심볼 간 날짜가 맞지 않은 시뮬레이션을 썼고, 일부 글에는 원문에 없는 숫자가 있었습니다. 각 글 맨 위에 철회 또는 정정 안내를 달았습니다. 자세한 내용은 [docs/audit-2026-12.md](docs/audit-2026-12.md)를 참고하세요.

## 14가지 교훈

PF는 수익 팩터, IS/OOS는 표본 내/표본 외, MaxDD는 최대 낙폭, Calmar는 연 수익률 ÷ MaxDD, 손익비는 평균 수익 ÷ 평균 손실, N은 거래 수입니다.

- **01** · ~~3년 백테스트는 폭락을 숨겼습니다: 코로나·루나·FTX를 포함하자 MaxDD가 6.7% → 13.2%로 뛰었습니다~~ **철회** → [#001](insights/post_001/post_001_3yr_vs_6yr_crash_test.md)
- **02** · ~~균형 잡힌 손익비는 손익분기 대비 21–22pp 마진을 유지했고, 승률 68.5%는 6pp뿐이었습니다~~ **철회** → [#002](insights/post_002/post_002_wr_vs_rr.md)
- **03** · ~~롱-숏 우위가 매년 줄어 음수로 역전됐습니다 (+1.84pp → −0.24pp)~~ **철회** → [#003](insights/post_003/post_003_long_short_reversal.md)
- **04** · ~~종목을 20 → 50개로 늘리자 MaxDD는 유지되면서 Sharpe가 올랐고, 개선의 대부분은 20 → 30개 구간에서 나왔습니다~~ **철회** → [#004](insights/post_004/post_004_universe_expansion.md)
- **05** · Calmar는 동시 슬롯 10개에서 정점이었지만, 지표가 만든 착시였습니다 *(정정)* → [#005](insights/post_005/post_005_slot_count_sweet_spot.md)
- **06** · 트레일링 스탑 24개 변형 중 최고는 칼마를 1.8% 올렸고, 느슨한 쪽은 최대 11% 낮췄습니다 *(정정)* → [#006](insights/post_006/post_006_trailing_stop_already_good.md)
- **07** · 레짐 적응형 파라미터는 거래를 28% 줄이고 Calmar를 5.8 → 3.1로 낮췄지만, 이 지표는 거래 수가 적으면 불리합니다 *(정정)* → [#007](insights/post_007/post_007_dynamic_params_failed.md)
- **08** · 5슬롯×1x와 1슬롯×5x는 수익이 비슷했지만 MaxDD는 72.9% vs 99.8%로 갈렸습니다 *(정정)* → [#008](insights/post_008/post_008_leverage_vs_slots.md)
- **09** · 부트스트랩 1만 경로 중 99.1%가 수익을 냈지만 MaxDD 중앙값은 73.6%였습니다 *(정정)* → [#009](insights/post_009/post_009_monte_carlo_humility.md)
- **10** · 부분청산+트레일은 25칸 모두 손익비 ≥ 1을 넘겼고, 고정 TP/SL은 25칸 중 10칸에 그쳤습니다 *(정정)* → [#010](insights/post_010/post_010_exit_mode_beats_tpsl.md)
- **11** · IS PF 2.16이 OOS 1.38로 떨어졌고, 7개 변형 모두 OOS/IS 0.85 기준을 넘지 못했습니다 *(정정)* → [#011](insights/post_011/post_011_is_oos_divergence.md)
- **12** · 132개 중 68개가 PF > 1, N > 1,000, 손실 연도 1개 이하를 통과했습니다. "단 1개"라는 기존 제목은 틀렸습니다 *(정정)* → [#012](insights/post_012/post_012_yearly_consistency.md)
- **13** · 하프 켈리는 154.6x를 제시했고, 실제 레버리지는 그보다 훨씬 낮은 30x였습니다 *(정정)* → [#013](insights/post_013/post_013_kelly_leverage.md)
- **14** · 한 거래에서 백테스트 +$125, 실거래 −$33. 봉 종가 체결로 다시 계산하자 한 전략의 PF가 1.975 → 1.025로 떨어졌습니다 *(정정)* → [#014](insights/post_014/post_014_mfe_exit_gap.md)

## 빠른 시작

`matplotlib`과 `numpy`만 있으면 본문에 수록된 수치로 모든 차트를 로컬에서 다시 그릴 수 있습니다:

```bash
git clone https://github.com/younghwan91/crypto-quant-insights.git
cd crypto-quant-insights
uv run --with matplotlib --with numpy python insights/post_011/post_011_is_oos_divergence.py
```

각 `insights/post_XXX/` 폴더에는 `.md` 본문, `.png` 차트, `.txt` 링크드인 요약문, `.py` 차트 재현 스크립트가 함께 들어 있습니다.

## 포스트 목록

| | 포스트 | 핵심 발견 |
|---|---|---|
| <a href="insights/post_001/post_001_3yr_vs_6yr_crash_test.md"><img src="insights/post_001/post_001_3yr_vs_6yr_crash_test.png" width="160" alt="포스트 001 차트"></a> | **001 · [3년짜리 크립토 백테스트에 속기 쉬운 이유](insights/post_001/post_001_3yr_vs_6yr_crash_test.md)**<br>폭락 내성 | **철회.** 코로나, 루나, FTX가 기간에 포함되자 3년 백테스트 1위 설정의 MaxDD가 6.7% → 13.2%로 치솟은 반면, 2슬롯 설정은 +0.6pp 변화에 그쳤습니다. |
| <a href="insights/post_002/post_002_wr_vs_rr.md"><img src="insights/post_002/post_002_wr_vs_rr.png" width="160" alt="포스트 002 차트"></a> | **002 · [승률 70% vs 손익비 2:1 — 실제로 살아남는 것은?](insights/post_002/post_002_wr_vs_rr.md)**<br>위험 대비 보상 비율 | **철회.** 68.5% 승률 기준선은 손익분기점 대비 여유가 6pp뿐이었지만, 균형 잡힌 손익비(1.16–1.22)는 상승·횡보·하락장 모두에서 21–22pp의 마진을 유지했습니다. |
| <a href="insights/post_003/post_003_long_short_reversal.md"><img src="insights/post_003/post_003_long_short_reversal.png" width="160" alt="포스트 003 차트"></a> | **003 · [더 이상 통하지 않는 롱 편향](insights/post_003/post_003_long_short_reversal.md)**<br>방향성 우위 | **철회.** 17,165건의 거래에 걸쳐 롱-숏 기댓값(EV) 격차가 매년 축소되어 +1.84pp(2020-21) → −0.24pp(2025-26)로 역전됐습니다. |
| <a href="insights/post_004/post_004_universe_expansion.md"><img src="insights/post_004/post_004_universe_expansion.png" width="160" alt="포스트 004 차트"></a> | **004 · [종목 수가 늘어나면 알파도 커질까요?](insights/post_004/post_004_universe_expansion.md)**<br>유니버스 선정 | **철회.** 심볼을 20개 → 50개로 늘리자 MaxDD는 거의 유지(단계당 +0.1pp)되면서 샤프 지수와 거래당 평균 PnL이 상승했으며, 개선의 대부분은 20 → 30개 구간에서 나왔습니다. |
| <a href="insights/post_005/post_005_slot_count_sweet_spot.md"><img src="insights/post_005/post_005_slot_count_sweet_spot.png" width="160" alt="포스트 005 차트"></a> | **005 · [동시 보유 슬롯 수의 스위트 스팟](insights/post_005/post_005_slot_count_sweet_spot.md)**<br>포지션 사이징 | **정정.** 칼마(Calmar) 비율은 동시 슬롯 10개에서 정점이었지만, 거래 수가 많을수록 유리해지는 지표가 만든 결과입니다. 일일 거래 횟수는 10개 이후 포화됩니다. |
| <a href="insights/post_006/post_006_trailing_stop_already_good.md"><img src="insights/post_006/post_006_trailing_stop_already_good.png" width="160" alt="포스트 006 차트"></a> | **006 · [현재 트레일링 스톱만으로도 이미 충분할 수 있습니다](insights/post_006/post_006_trailing_stop_already_good.md)**<br>청산 메커니즘 | **정정.** 24가지 트레일링 변형 실험에서 계단식 상향, 최대 보유 기간, VWMA 하한선은 효과가 없었고(러너는 평균 6.9봉 내 청산), 더 타이트한 ATR 트레일은 칼마를 1.8% 올린 반면 느슨한 트레일은 최대 11% 낮췄습니다. |
| <a href="insights/post_007/post_007_dynamic_params_failed.md"><img src="insights/post_007/post_007_dynamic_params_failed.png" width="160" alt="포스트 007 차트"></a> | **007 · [동적 파라미터를 시도해 봤습니다. 승자는 정적 파라미터였습니다.](insights/post_007/post_007_dynamic_params_failed.md)**<br>파라미터 강건성 | **정정.** 국면 적응형 파라미터는 PF를 0.03 소폭 올렸지만 거래 횟수를 28% 줄이고 칼마를 5.8 → 3.1로 떨어뜨려 최종 채택하지 않았습니다. |
| <a href="insights/post_008/post_008_leverage_vs_slots.md"><img src="insights/post_008/post_008_leverage_vs_slots.png" width="160" alt="포스트 008 차트"></a> | **008 · [레버리지 확대 vs 포지션 분산?](insights/post_008/post_008_leverage_vs_slots.md)**<br>리스크 스케일링 | **정정.** 5슬롯 × 1배와 1슬롯 × 5배는 수익률은 비슷하지만 MaxDD는 72.9% vs 99.8%로 갈립니다. 5슬롯은 총 노출이 최대 5배라서 같은 레버리지끼리의 비교는 아닙니다. |
| <a href="insights/post_009/post_009_monte_carlo_humility.md"><img src="insights/post_009/post_009_monte_carlo_humility.png" width="160" alt="포스트 009 차트"></a> | **009 · [몬테카를로가 가르쳐준 겸손함](insights/post_009/post_009_monte_carlo_humility.md)**<br>낙폭 추정 | **정정.** 10,000회 부트스트랩 경로 중 99.1%가 수익으로 끝났지만 MaxDD 중앙값도 73.6%에 달했고, 평균 수익은 중앙값의 12배였습니다. |
| <a href="insights/post_010/post_010_exit_mode_beats_tpsl.md"><img src="insights/post_010/post_010_exit_mode_beats_tpsl.png" width="160" alt="포스트 010 차트"></a> | **010 · [미처 최적화하지 않는 청산 방식](insights/post_010/post_010_exit_mode_beats_tpsl.md)**<br>청산 전략 | **정정.** 고정 TP/SL은 25개 그리드 중 10개만 손익비 ≥ 1을 달성한 반면, 분할 익절 + 트레일은 25개 전부가 달성했습니다. PF는 101개 변형 전체에서 1.23–1.35로 거의 움직이지 않았고, 분할 익절의 손익비는 나머지와 직접 비교할 수 없습니다. |
| <a href="insights/post_011/post_011_is_oos_divergence.md"><img src="insights/post_011/post_011_hero.png" width="160" alt="포스트 011 차트"></a> | **011 · [IS PF는 2.16이었지만, OOS PF는 1.38이었습니다](insights/post_011/post_011_is_oos_divergence.md)**<br>워크포워드 현실성 | **정정.** 연도 기준으로 나눠 다시 채점한 7개 변형(OOS 구간은 선택 과정에서 이미 본 데이터)에서 OOS/IS 비율은 0.45–0.64였으며, 0.85 기준을 넘은 변형은 7개 중 0개였습니다. |
| <a href="insights/post_012/post_012_yearly_consistency.md"><img src="insights/post_012/post_012_yearly_consistency.png" width="160" alt="포스트 012 차트"></a> | **012 · [132개 설정을 테스트했습니다. 매년 수익을 낸 것은 단 1개뿐입니다.](insights/post_012/post_012_yearly_consistency.md)**<br>연도별 일관성 | **정정.** 132개 중 68개가 PF > 1, N > 1,000, 손실 연도 1개 이하를 통과했고, 손실 연도가 아예 없는 설정도 여러 개였습니다. |
| <a href="insights/post_013/post_013_kelly_leverage.md"><img src="insights/post_013/post_013_kelly_leverage.png" width="160" alt="포스트 013 차트"></a> | **013 · [켈리는 154배라 했지만 30배만 쓰는 이유](insights/post_013/post_013_kelly_leverage.md)**<br>포지션 사이징 | **정정.** 승률이 25.9% → 62.9%로 오르며 하프 켈리가 약 5배(30.7배 → 154.6배) 뛰었지만, 켈리는 포트폴리오가 아니라 개별 거래 기준이므로 레버리지는 30배로 유지했습니다. |
| <a href="insights/post_014/post_014_mfe_exit_gap.md"><img src="insights/post_014/post_014_mfe_exit_gap.png" width="160" alt="포스트 014 차트"></a> | **014 · [백테스트는 +$125, 실전은 -$33. 같은 신호, 같은 봉.](insights/post_014/post_014_mfe_exit_gap.md)**<br>체결 모델 | **정정.** 모멘텀 전략 거래 4,343건을 봉 마감 트레일 청산으로 다시 계산하자 PF가 1.975 → 1.025로 떨어졌습니다. |

## 주의사항

- **실전 운용 실적이 아닙니다:** 이 저장소는 과거 데이터 백테스트의 검증 과정을 기록한 것이며, 감사된 펀드 수익률이 아닙니다.
- **투자 조언이 아닙니다:** 어떤 파라미터 설정이나 시그널도 향후 시장 국면에서 계속 작동한다고 주장하지 않습니다.
- **완료된 기록입니다:** 실험은 끝났고 추가 실험 계획은 없습니다. 질문에는 이미 있는 글과 데이터로 답합니다.
- **시스템 코드는 별도 저장소에 있습니다:** 기반 엔진은 [quantbox](https://github.com/younghwan91/quantbox)이며, 이 저장소는 분석 결과와 차트 재현 스크립트를 담고 있습니다.

## 같은 저자의 도구

- [quantbox](https://github.com/younghwan91/quantbox): 이 결과를 측정한 오픈소스 엔진입니다.
- [crypto-pair-trading](https://github.com/younghwan91/crypto-pair-trading): 관련 크립토 전략 연구입니다.
- [kiwoom-client](https://github.com/younghwan91/kiwoom-client): 키움증권 API 파이썬 클라이언트입니다.
- [fin-checkup](https://github.com/younghwan91/fin-checkup): DART 공시로 계산한 상장사 재무 신호등입니다.

## 커뮤니티 및 작성자

- **질문 및 토론:** [GitHub Issues](https://github.com/younghwan91/crypto-quant-insights/issues)
- **작성자:** Younghwan Chae · [GitHub @younghwan91](https://github.com/younghwan91) · [LinkedIn](https://www.linkedin.com/in/younghwan-chae/)

## 라이선스

[MIT](LICENSE) — 차트와 스크립트는 자유롭게 재사용할 수 있습니다. 단, 본 전략의 손익(P&L)을 본인의 백테스트 결과인 것처럼 주장하지 마시기 바랍니다.
