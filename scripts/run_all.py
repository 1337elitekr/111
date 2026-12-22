"""저녁 마감 보고.

전체: python3 scripts/run_all.py
부서별: python3 scripts/run_all.py forecast   (order, hygiene, sales, ceo)
"""
import sys
from datetime import timedelta

import forecast, hygiene, order, sales
from common import label, save


def main():
    first = forecast.forecast()[0]
    base = first["day"] - timedelta(days=1)
    want = sys.argv[1] if len(sys.argv) > 1 else "all"
    jobs = {"forecast": ("01_forecast.md", forecast), "order": ("02_order.md", order),
            "hygiene": ("03_hygiene.md", hygiene), "sales": ("04_sales.md", sales)}
    if want not in (*jobs, "ceo", "all"):
        sys.exit("사용 가능: " + ", ".join((*jobs, "ceo", "all")))
    for key, (name, mod) in jobs.items():
        if want in (key, "all"):
            path = save(base, name, mod.report(base))
            if want == key:
                print(path.read_text(encoding="utf-8"))
                return
    orders, urgent = order.plan()
    due = min(o["delivery"] for o in orders)
    cost = sum(o["cost"] for o in orders if o["delivery"] == due)
    bad = [r for r in hygiene.check(base) if r["state"] in ("폐기", "내일까지")]
    text = [f"# 대표 종합보고 {base}", "", "## 책임자가 결정할 일", ""]
    n = 1
    for u in urgent:
        text.append(f"{n}. **{u['item']} 부족**: {label(u['day'])} 조식에 {u['short']:.1f}{u['unit']} 모자람. 대체 메뉴 또는 당일 구매 결정")
        n += 1
    text.append(f"{n}. **발주 승인**: {label(due)} 입고분 {cost:,.0f}원")
    n += 1
    for r in bad:
        act = "실물 확인 후 폐기" if r["state"] == "폐기" else "우선 사용"
        text.append(f"{n}. **{r['item']} {r['qty']}**: 소비기한 {label(r['expiry'])}, {act}")
        n += 1
    text += ["", "## 내일 조식", "",
             f"- {label(first['day'])}, 예약 {first['rooms']}실, 예상 {first['guests']}명",
             f"- 부별 예상: 1부 {first['parts'][0]}명, 2부 {first['parts'][1]}명, 3부 {first['parts'][2]}명", "",
             "세부 보고: 01_forecast.md, 02_order.md, 03_hygiene.md, 04_sales.md"]
    print(save(base, "00_ceo_report.md", "\n".join(text)).read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
