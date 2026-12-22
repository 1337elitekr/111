"""공통 함수. 표준 라이브러리만 사용한다."""
import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
WEEK = "월화수목금토일"
PARTS = ["1부", "2부", "3부"]


def read_csv(name):
    with open(DATA / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def d(text):
    return date.fromisoformat(text)


HOLIDAYS = {date(2026, 12, 25), date(2027, 1, 1)}   # 새해가 되면 추가한다.


def day_kind(day):
    return "주말·공휴일" if day.weekday() >= 5 or day in HOLIDAYS else "평일"


def label(day):
    return f"{day.month}/{day.day}({WEEK[day.weekday()]})"


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def save(base, name, text):
    folder = ROOT / "outputs" / base.isoformat()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(text.rstrip() + "\n", encoding="utf-8")
    return folder / name


def next_day(day, n=1):
    return day + timedelta(days=n)
