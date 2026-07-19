with open("Задание 8.txt", encoding="utf-8") as f:
    s = f.read().strip()

n = len(s)
def is_match(i):
    return s[i]=='2' and s[i+2]=='0' and s[i+4]=='2' and s[i+6]=='6'

left = 0
count = 0
best = 0
for right in range(n):
    i = right - 6
    if i >= 0 and is_match(i):
        count += 1
    while count > 10:
        if left + 6 <= right and is_match(left):
            count -= 1
        left += 1
    best = max(best, right - left + 1)

print(best)