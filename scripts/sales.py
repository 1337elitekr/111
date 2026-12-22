"""영업: 요금 가정으로 고객 수별 손익을 계산하고 제안서 초안을 만든다."""
import math
from common import table

PRICE = 390_000        # 호텔 1곳 월 구독료 (가정)
VARIABLE = 80_000      # 호텔 1곳당 AI 사용료, 서버비 (가정)
FIXED = 3_000_000      # 월 고정비: 고객 지원, 유지보수 (가정)


def profit(n):
    return n * (PRICE - VARIABLE) - FIXED


def breakeven():
    return math.ceil(FIXED / (PRICE - VARIABLE))


def report(base):
    rows = [[f"{n}곳", f"{n * PRICE / 1e4:,.0f}만 원", f"{(n * VARIABLE + FIXED) / 1e4:,.0f}만 원",
             f"{profit(n) / 1e4:,.0f}만 원"] for n in (5, 10, 30, 50)]
    return f"""# 제안서 초안: 조식 주방 운영 구독

**대상**: 조식 뷔페를 직접 운영하는 중소형 호텔

**해결하는 문제**
- 발주량을 담당자의 감으로 정해 남거나 모자란다.
- 소비기한 확인과 라벨 작성을 손으로 한다.
- 주방이 입장 상황을 몰라 추가 조리 시점을 놓친다.

**제공 내용**: 매일 저녁 수요예측·발주안·위생 점검 보고, 조식 중 추가 조리 안내, 월간 성과 보고

**요금**: 월 {PRICE:,}원, 첫 4주 무료 시범 운영

**시범 운영에서 함께 측정할 지표**: 폐기 금액, 품절 횟수, 발주 작성 시간. 도입 전 2주와 비교한다.

## 내부용: 월 손익 추정 (모든 단가는 가정)

{table(["고객", "매출", "비용", "이익"], rows)}

손익분기: 고객 {breakeven()}곳. 대표자 인건비와 영업비는 넣지 않았다.
"""
