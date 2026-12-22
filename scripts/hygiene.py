"""위생: 소비기한을 점검하고 라벨 문구를 만든다."""
from common import d, label, read_csv, table

ORDER = ["폐기", "내일까지", "3일 이내", "정상"]


def check(base):
    units = {r["item"]: r["unit"] for r in read_csv("items.csv")}
    rows = []
    for r in read_csv("inventory.csv"):
        left = (d(r["expiry"]) - base).days
        state = "폐기" if left < 0 else "내일까지" if left <= 1 else "3일 이내" if left <= 3 else "정상"
        rows.append({"item": r["item"], "qty": f"{r['qty']}{units[r['item']]}",
                     "expiry": d(r["expiry"]), "state": state})
    return sorted(rows, key=lambda x: (ORDER.index(x["state"]), x["expiry"]))


def report(base):
    rows = check(base)
    text = "# 위생 점검 보고\n\n" + table(
        ["상태", "품목", "수량", "소비기한"],
        [[r["state"], r["item"], r["qty"], label(r["expiry"])] for r in rows])
    text += "\n\n## 라벨 문구\n\n```\n"
    for r in rows:
        if r["state"] != "폐기":
            text += f"[{r['item']}] {r['qty']} / 소비기한 {r['expiry']} / 점검 {base}\n"
    return text + "```\n\n폐기는 담당자가 실물을 확인한 뒤 실행한다.\n"
