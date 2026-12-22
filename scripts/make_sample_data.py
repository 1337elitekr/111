"""가상 호텔 '가온호텔'의 표본 데이터를 만든다. 실제 호텔 자료가 아니다."""
import csv
import random
from datetime import date, timedelta
from common import DATA, day_kind

random.seed(25)
BASE = date(2026, 12, 27)


def write(name, head, rows):
    with open(DATA / name, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)


rows = []
for i in range(28):
    day = BASE - timedelta(days=27 - i)
    weekend = day_kind(day) != "평일"
    rooms = random.randint(88, 112) if weekend else random.randint(48, 78)
    guests = round(rooms * random.gauss(2.6 if weekend else 2.1, 0.08))
    share = (0.22, 0.45) if weekend else (0.30, 0.42)
    p1 = round(guests * random.gauss(share[0], 0.02))
    p2 = round(guests * random.gauss(share[1], 0.02))
    rows.append([day, rooms, p1, p2, guests - p1 - p2])
write("history.csv", ["date", "rooms", "p1", "p2", "p3"], rows)

booked = [74, 70, 82, 96, 108, 112, 90, 62]
write("reservations.csv", ["date", "rooms"],
      [[BASE + timedelta(days=i + 1), r] for i, r in enumerate(booked)])

write("items.csv", ["item", "unit", "per_guest", "pack", "shelf_days", "unit_cost"], [
    ["계란", "개", 1.2, 30, 14, 280], ["베이컨", "kg", 0.035, 1, 10, 13500],
    ["소시지", "kg", 0.045, 1, 12, 9800], ["우유", "L", 0.15, 1, 7, 2600],
    ["플레인요거트", "kg", 0.06, 2, 8, 5200], ["식빵", "봉", 0.07, 1, 4, 3400],
    ["샐러드채소", "kg", 0.05, 1, 3, 8900], ["훈제연어", "kg", 0.02, 1, 7, 32000]])

write("inventory.csv", ["item", "qty", "expiry"], [
    ["계란", 210, "2027-01-05"], ["베이컨", 4, "2027-01-02"],
    ["소시지", 9, "2027-01-04"], ["우유", 14, "2026-12-28"],
    ["우유", 20, "2027-01-01"], ["플레인요거트", 12, "2026-12-29"],
    ["식빵", 13, "2026-12-29"], ["샐러드채소", 9, "2026-12-28"],
    ["훈제연어", 2, "2026-12-26"], ["훈제연어", 4, "2026-12-31"]])

log = []
for room in range(1, 75):
    part = random.choices([0, 1, 2], [0.30, 0.42, 0.28])[0]
    minute = [390, 450, 510][part] + min(int(random.expovariate(1 / 16)), 55)
    log.append([f"{minute // 60:02d}:{minute % 60:02d}", f"R{room:03d}",
                random.choices([1, 2, 3, 4], [12, 58, 20, 10])[0]])
write("checkin_log.csv", ["time", "room", "guests"], sorted(log))

write("production.csv", ["menu", "produced", "per_guest", "batch", "cook_min"], [
    ["스크램블에그", 90, 0.8, 20, 12], ["베이컨", 75, 0.7, 25, 15],
    ["소시지", 110, 0.7, 30, 12], ["팬케이크", 60, 0.5, 20, 10]])
