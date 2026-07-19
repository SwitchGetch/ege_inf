base = 39
def val(ch):
    return int(ch) if ch.isdigit() else ord(ch.upper()) - ord('A') + 10

F, K, P = val('F'), val('K'), val('P')  # 15, 20, 25

for x in range(base):
    n1 = F*base**3 + x*base**2 + 8*base + K
    n2 = 3*base**3 + x*base**2 + P*base + 2
    total = n1 + n2
    if total % 155 == 0:
        print(x, total // 155)
        break