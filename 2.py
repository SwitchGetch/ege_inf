N = 21135281
y_max = (N - 13)//11
x_max = (N - 11)//13
A = max(y_max//14 + 1, x_max//2 + 1)
print(A)