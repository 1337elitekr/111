"""현장 운영: 입장 기록으로 메뉴 소진 시점을 추정해 추가 조리를 안내한다.

사용법: python3 scripts/live.py 07:50
"""
import math
import sys
from common import read_csv, save, table
from forecast import forecast

CLOSE = 9 * 60 + 30
WINDOW = 20   # 최근 20분의 입장 속도를 쓴다.


def minutes(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def check(now_text):
    now, today = minutes(now_text), forecast()[0]
    log = [(minutes(r["time"]), int(r["guests"])) for r in read_csv("checkin_log.csv")]
    came = [g for t, g in log if t <= now]
    rate = sum(g for t, g in log if now - WINDOW < t <= now) / WINDOW
    rooms_left = max(today["rooms"] - len(came), 0) if now < CLOSE else 0
    guests_left = rooms_left * today["ratio"]
    rows = []
    for m in read_csv("production.csv"):
        per, batch, cook = float(m["per_guest"]), int(m["batch"]), int(m["cook_min"])
        stock = max(int(m["produced"]) - sum(came) * per, 0)
        need = guests_left * per
        runout = stock / (rate * per) if rate else math.inf
        gap = need - stock
        if gap <= 0:
            action = "추가 불필요"
        elif runout <= cook + 5:
            action = f"지금 {math.ceil(gap / batch) * batch}인분 조리"
        else:
            action = f"대기 ({min(max(runout - cook - 5, 5), WINDOW):.0f}분 뒤 재확인)"
        rows.append([m["menu"], round(stock), round(need),
                     "-" if math.isinf(runout) else f"{runout:.0f}분", action])
    return {"rooms": len(came), "guests": sum(came), "rooms_left": rooms_left,
            "rate": rate, "rows": rows, "day": today["day"]}


def report(now_text):
    r = check(now_text)
    return (f"# 현장 운영 안내 {now_text}\n\n- 입장 {r['rooms']}실 {r['guests']}명, 남은 객실 {r['rooms_left']}실\n"
            f"- 최근 {WINDOW}분 입장 속도: 분당 {r['rate']:.1f}명\n\n"
            + table(["메뉴", "남은 수량(추정)", "남은 수요", "소진까지", "안내"], r["rows"])
            + "\n\n남은 수량은 1인당 평균 소비로 추정한 값이다. 조리 여부는 주방 책임자가 정한다.\n")


if __name__ == "__main__":
    t = sys.argv[1] if len(sys.argv) > 1 else "07:50"
    text = report(t)
    save(check(t)["day"], f"live_{t.replace(':', '')}.md", text)
    print(text)
