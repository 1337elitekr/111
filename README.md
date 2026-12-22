# 모닝크루: 호텔 조식 주방을 운영하는 AI 회사

동국대학교 경영전문대학원 "나만의 AX 기업을 멀티에이전트로 구현하기" 과제입니다.

조식 뷔페 주방은 매일 같은 질문을 합니다. 내일 몇 명이 올까, 무엇을 얼마나 주문할까, 지금 더 구워야 할까. 모닝크루는 이 일을 AI 직원 다섯 명과 AI 대표가 나눠 맡고, 사람은 승인만 하도록 만든 회사입니다.

> 저장소에 나오는 가온호텔과 모든 수치는 가상입니다.

## 조직도

```mermaid
flowchart TD
    H[책임자: 사람] <-->|승인·보고| C[AI 대표]
    C --> F[수요예측]
    C --> P[발주]
    C --> Y[위생]
    C --> L[현장 운영]
    C --> S[영업]
    F -.예측 인원.-> P
    Y -.폐기 후보.-> C
```

| 직원 | 하는 일 | 업무 매뉴얼 |
|---|---|---|
| 대표 | 업무 분배, 보고 대조, 종합보고 | [CLAUDE.md](CLAUDE.md) |
| 수요예측 | 날짜별·부별 인원 예측 | [forecaster.md](.claude/agents/forecaster.md) |
| 발주 | 소비기한과 입고 요일을 반영한 발주안 | [purchaser.md](.claude/agents/purchaser.md) |
| 위생 | 폐기 후보, 라벨 문구 | [hygiene-officer.md](.claude/agents/hygiene-officer.md) |
| 현장 운영 | 조식 중 추가 조리 안내 | [floor-manager.md](.claude/agents/floor-manager.md) |
| 영업 | 제안서, 손익 추정 | [sales-manager.md](.claude/agents/sales-manager.md) |

## 설계 원칙

**계산은 프로그램이, 판단은 AI가, 결정은 사람이 합니다.** 언어모델은 계산을 틀릴 수 있어 발주량은 파이썬이 구합니다. AI 직원은 결과를 해석하고 예외를 찾습니다. 발주와 폐기는 사람이 승인합니다.

## 실행 방법

클로드코드에서 이 폴더를 열고 입력합니다.

```
/morning-briefing
/live-check 07:50
```

AI 없이 계산만 확인할 수도 있습니다. 파이썬 3.9 이상이면 되고 추가 설치는 없습니다.

```bash
python3 scripts/run_all.py
python3 scripts/live.py 07:50
python3 -m unittest discover tests
```

윈도우에서 `python3`가 없으면 `python`으로 바꿔 실행합니다.

## 실행 결과 예시

- [대표 종합보고](outputs/2026-12-27/00_ceo_report.md)
- [수요예측](outputs/2026-12-27/01_forecast.md) · [발주안](outputs/2026-12-27/02_order.md) · [위생 점검](outputs/2026-12-27/03_hygiene.md) · [제안서 초안](outputs/2026-12-27/04_sales.md)
- [07:50 현장 안내](outputs/2026-12-28/live_0750.md)

위 결과 파일은 `scripts/`의 프로그램이 만든 원본입니다.

## 폴더 구조

```
CLAUDE.md             대표의 역할과 회사 공통 원칙
.claude/agents/       AI 직원 5명의 업무 매뉴얼
.claude/skills/       반복 업무 2개 (저녁 마감 보고, 조식 중 확인)
data/                 가상 호텔 데이터
scripts/              계산 프로그램
tests/                계산 검증
outputs/              실행 결과
```

## 한계와 다음 단계

- 가상 데이터로만 확인했습니다. 실제 주방에서 예측 오차와 폐기량을 재야 합니다.
- 단체 예약과 지역 행사는 예측에 들어가지 않습니다.
- 재고와 입장 기록은 CSV로 넣습니다. 다음 단계는 QR 입장과 재고 입력 화면 연결입니다.
- 요금과 비용은 가정입니다. 시범 운영으로 검증합니다.
