def f(x):
    return x**3 - 2*x - 5


def bisection(a, b, tol=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        print("Bisection method not applicable on this interval")
        return None

    for i in range(max_iter):
        mid = (a + b) / 2

        if abs(f(mid)) < tol:
            print(f"Root found after {i+1} iterations")
            return mid

        if f(a) * f(mid) < 0:
            b = mid
        else:
            a = mid

    return (a + b) / 2


# Given interval
a = 2
b = 3

root = bisection(a, b)
print("Approximate root:", root)
