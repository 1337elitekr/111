"""발주: 소비기한을 반영해 날짜별 재고를 모의 계산하고 입고일별 발주량을 구한다."""
import math
from datetime import timedelta
from common import d, label, read_csv, table
from forecast import forecast

DELIVERY = {0, 2, 4}   # 입고 요일: 월, 수, 금. 전날 준비하므로 입고분은 다음 날 조식부터 쓴다.
BUFFER = 1.10          # 안전 여유 10%


def use(lots, day, need):
    """소비기한이 남은 것 중 임박한 것부터 쓴다. 부족량을 돌려준다."""
    for lot in sorted(lots, key=lambda x: x[1]):
        if lot[1] < day or need <= 0:
            continue
        take = min(lot[0], need)
        lot[0] -= take
        need -= take
    return max(need, 0)


def coverage(delivery, last):
    """입고 다음 날부터 그다음 입고일 조식까지."""
    days, day = [], delivery + timedelta(days=1)
    while day <= last:
        days.append(day)
        if day.weekday() in DELIVERY:
            break
        day += timedelta(days=1)
    return days


def plan():
    guests = {x["day"]: x["guests"] for x in forecast()}
    last = max(guests)
    orders, urgent = [], []
    for it in read_csv("items.csv"):
        per, pack = float(it["per_guest"]), float(it["pack"])
        lots = [[float(r["qty"]), d(r["expiry"])] for r in read_csv("inventory.csv")
                if r["item"] == it["item"]]
        for day in sorted(guests):
            short = use(lots, day, guests[day] * per)
            if short > 1e-9:
                urgent.append({"day": day, "item": it["item"], "short": short, "unit": it["unit"]})
            days = coverage(day, last) if day.weekday() in DELIVERY else []
            if not days:
                continue
            trial = [lot[:] for lot in lots]
            need = sum(use(trial, x, guests[x] * per * BUFFER) for x in days)
            qty = math.ceil(need / pack - 1e-9) * pack
            if qty:
                lots.append([qty, day + timedelta(days=int(it["shelf_days"]))])
                orders.append({"delivery": day, "item": it["item"], "qty": qty, "unit": it["unit"],
                               "cost": qty * int(it["unit_cost"]), "until": days[-1]})
    return orders, urgent


def report(base):
    orders, urgent = plan()
    out = ["# 발주안 (승인 대기)", ""]
    if urgent:
        out += ["## 긴급: 정기 입고 전에 부족한 품목", "",
                table(["조식일", "품목", "부족량"],
                      [[label(u["day"]), u["item"], f"{u['short']:.1f}{u['unit']}"] for u in urgent]), "",
                "정기 발주로는 해결되지 않는다. 대체 메뉴나 당일 구매를 책임자가 결정한다.", ""]
    for day in sorted({o["delivery"] for o in orders}):
        rows = [o for o in orders if o["delivery"] == day]
        out += [f"## {label(day)} 입고분 (발주 마감 {label(day - timedelta(days=1))}, "
                f"{label(rows[0]['until'])} 조식까지)", "",
                table(["품목", "발주량", "예상 금액"],
                      [[o["item"], f"{o['qty']:g}{o['unit']}", f"{o['cost']:,.0f}원"] for o in rows]), "",
                f"소계 {sum(o['cost'] for o in rows):,.0f}원", ""]
    out += [f"**합계 {sum(o['cost'] for o in orders):,.0f}원**", "",
            "조건: 입고는 월·수·금, 안전 여유 10%, 포장 단위 올림. 뒤 입고분은 다음 실행 때 실제 재고로 다시 계산한다."]
    return "\n".join(out)
