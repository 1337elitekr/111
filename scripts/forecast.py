"""수요예측: 과거 4주 기록에서 객실당 인원과 부별 비중을 구해 예약 객실에 적용한다."""
import math
from common import PARTS, d, day_kind, label, read_csv, table


def forecast():
    stat = {k: [0, 0, 0, 0] for k in ("평일", "주말·공휴일")}
    for r in read_csv("history.csv"):
        s = stat[day_kind(d(r["date"]))]
        for i, k in enumerate(("rooms", "p1", "p2", "p3")):
            s[i] += int(r[k])
    result = []
    for r in read_csv("reservations.csv"):
        day, rooms = d(r["date"]), int(r["rooms"])
        kind = day_kind(day)
        s = stat[kind]
        parts = [math.ceil(rooms * p / s[0]) for p in s[1:]]
        result.append({"day": day, "kind": kind, "rooms": rooms,
                       "parts": parts, "guests": sum(parts),
                       "ratio": sum(s[1:]) / s[0]})
    return result


def report(base):
    f = forecast()
    peak = max(f, key=lambda x: x["guests"])
    rows = [[label(x["day"]), x["kind"], x["rooms"], *x["parts"], f"**{x['guests']}**"] for x in f]
    first = f[0]
    busiest = PARTS[first["parts"].index(max(first["parts"]))]
    return (f"# 수요예측 보고\n\n- 내일 {label(first['day'])}: {first['rooms']}실, 예상 {first['guests']}명, "
            f"가장 붐비는 시간은 {busiest}\n- 기간 내 최대: {label(peak['day'])} {peak['guests']}명\n\n"
            + table(["조식일", "구분", "예약 객실", *PARTS, "합계"], rows)
            + "\n\n근거: 최근 4주 입장 기록의 평일과 주말·공휴일의 객실당 인원. 단체 예약은 반영하지 않으므로 사람이 확인한다.\n")
