cnt = 0
with open("Задание 3.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        vals = list(map(int, line.split()))

        mn = min(vals)
        mn_count = vals.count(mn)
        if mn_count not in (2, 3):
            continue

        rest = [v for v in vals if v != mn]
        if len(rest) != len(set(rest)):
            continue

        lo, hi = min(rest), max(rest)
        middle_sum = sum(rest) - lo - hi
        if lo + hi > middle_sum:
            cnt += 1

print(cnt)