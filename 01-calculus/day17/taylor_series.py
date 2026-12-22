"""Day17 Lecture 18: Taylor series / 泰勒级数.
Polynomial built from derivatives at a point approximates f nearby;
radius of convergence decides where the infinite sum equals f."""
import math

def taylor_exp(x, n):   # e^x = sum x^k/k!, all x
    return sum(x**k / math.factorial(k) for k in range(n))
def taylor_sin(x, n):   # sin x = x - x^3/3! + x^5/5! - ...
    return sum((-1)**k * x**(2*k+1) / math.factorial(2*k+1) for k in range(n))
def taylor_cos(x, n):
    return sum((-1)**k * x**(2*k) / math.factorial(2*k) for k in range(n))
def taylor_ln1p(x, n):  # ln(1+x), converges -1 < x <= 1
    return sum((-1)**(k+1) * x**k / k for k in range(1, n+1))
def taylor_geom(x, n):  # 1/(1-x) = 1+x+x^2+..., |x|<1
    return sum(x**k for k in range(n))
def taylor_arctan(x, n):
    return sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(n))

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

chk("e^1 series = e", abs(taylor_exp(1, 20) - math.e) < 1e-12)
chk("e^2 series", abs(taylor_exp(2, 30) - math.e**2) < 1e-10)
chk("sin(0.5) series", abs(taylor_sin(0.5, 10) - math.sin(0.5)) < 1e-12)
chk("cos(1) series", abs(taylor_cos(1, 12) - math.cos(1)) < 1e-12)
chk("sin^2+cos^2 via series =1", abs(taylor_sin(0.7,12)**2 + taylor_cos(0.7,12)**2 - 1) < 1e-10)
chk("ln(1.5) series x=0.5", abs(taylor_ln1p(0.5, 60) - math.log(1.5)) < 1e-12)
chk("ln2 alternating x=1 slow", abs(taylor_ln1p(1, 2000) - math.log(2)) < 1e-3)
chk("geom 1/(1-0.5)=2", abs(taylor_geom(0.5, 60) - 2) < 1e-12)
chk("geom diverges x=2 partials grow", taylor_geom(2, 10) > 1000)
chk("arctan(1)=pi/4 slow", abs(taylor_arctan(1, 2000) - math.pi/4) < 1e-3)
chk("error shrinks with more terms", abs(taylor_exp(1,5)-math.e) > abs(taylor_exp(1,10)-math.e))
# derivative of sin series term-by-term = cos series (power series differentiate inside radius)
def d_sin_series(x, n):  # d/dx [(-1)^k x^(2k+1)/(2k+1)!] = (-1)^k x^(2k)/(2k)!
    return sum((-1)**k * (2*k+1) * x**(2*k) / math.factorial(2*k+1) for k in range(n))
chk("d/dx sin series = cos series", abs(d_sin_series(0.4, 10) - taylor_cos(0.4, 10)) < 1e-12)

passed = sum(1 for _, ok in checks if ok)
for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
print(f"{passed}/{len(checks)} pass")
assert passed == len(checks)
