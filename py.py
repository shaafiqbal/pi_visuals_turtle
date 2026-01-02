import turtle
from decimal import Decimal, getcontext

# Set precision
getcontext().prec = 60

def compute_pi():
    C = 426880 * Decimal(10005).sqrt()
    M = 1
    L = 13591409
    X = 1
    K = 6
    S = L

    for i in range(1, 10):
        M = (M * (K**3 - 16*K)) // (i**3)
        L += 545140134
        X *= -262537412640768000
        S += Decimal(M * L) / X
        K += 12

    return C / S

pi = compute_pi()
print("High precision π =", pi)
