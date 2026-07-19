target, start = 76, 11

def A(n): return n + n % 10
def B(n): return n + int(str(n)[0])
def C(n): return n + sum(int(c) for c in str(n))

count = 0
def dfs(n):
    global count
    if n == target:
        count += 1; return
    if n > target:
        return
    for f in (A, B, C):
        m = f(n)
        if m != n:
            dfs(m)

dfs(start)
print(count)