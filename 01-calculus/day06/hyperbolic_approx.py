"""Day 6 numeric verification: hyperbolic functions & linear approximation.
第6天数值验证：双曲函数与线性近似。Central differences vs analytic derivatives,
approximation errors vs true values, Newton convergence.
"""
import math

passed = 0
failed = []


def check(name, cond):
    global passed
    if cond:
        passed += 1
    else:
        failed.append(name)


def approx(a, b, tol=1e-6):
    return abs(a - b) < tol


def deriv(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


sinh, cosh, tanh = math.sinh, math.cosh, math.tanh

# Definitions from exp / 由 e^x 定义
for x in (-1.3, 0.0, 0.7, 2.0):
    check(f"sinh def {x}", approx(sinh(x), (math.exp(x) - math.exp(-x)) / 2, 1e-12))
    check(f"cosh def {x}", approx(cosh(x), (math.exp(x) + math.exp(-x)) / 2, 1e-12))
    check(f"identity {x}", approx(cosh(x) ** 2 - sinh(x) ** 2, 1.0, 1e-12))
    check(f"parity {x}", approx(sinh(-x), -sinh(x), 1e-12) and approx(cosh(-x), cosh(x), 1e-12))

# Derivatives / 求导
for x in (-0.8, 0.0, 1.1):
    check(f"sinh' {x}", approx(deriv(sinh, x), cosh(x), 1e-6))
    check(f"cosh' {x}", approx(deriv(cosh, x), sinh(x), 1e-6))
    check(f"tanh' {x}", approx(deriv(tanh, x), 1 / cosh(x) ** 2, 1e-6))
    check(f"sinh(x^2)' {x}", approx(deriv(lambda t: sinh(t * t), x), 2 * x * cosh(x * x), 1e-5))
    check(f"ln cosh' {x}", approx(deriv(lambda t: math.log(cosh(t)), x), tanh(x), 1e-6))

# Inverse hyperbolic / 反双曲
for x in (-2.0, 0.0, 1.5):
    check(f"arsinh' {x}", approx(deriv(math.asinh, x), 1 / math.sqrt(x * x + 1), 1e-6))
    check(f"arsinh log form {x}", approx(math.asinh(x), math.log(x + math.sqrt(x * x + 1)), 1e-12))
for x in (-0.5, 0.3):
    check(f"artanh' {x}", approx(deriv(math.atanh, x), 1 / (1 - x * x), 1e-6))

# Linear approximation: estimate close, error second-order, sign from concavity
est = 2 + 0.01 / 4
check("sqrt4.01 est", approx(est, 2.0025, 1e-12))
check("sqrt4.01 error small", 0 < est - math.sqrt(4.01) < 1e-5)  # concave down: tangent above
check("sin0.1 approx", abs(0.1 - math.sin(0.1)) < 2e-4)
check("e^0.02 approx", abs(1.02 - math.exp(0.02)) < 3e-4)
check("ln1.03 approx", abs(0.03 - math.log(1.03)) < 5e-4)
check("(1.001)^10 approx", abs(1.01 - 1.001 ** 10) < 1e-4)
# Halving the step quarters the error (second order) / 步长减半误差变四分之一
e1 = abs((2 + 0.04 / 4) - math.sqrt(4.04))
e2 = abs((2 + 0.02 / 4) - math.sqrt(4.02))
check("error second order", 3.5 < e1 / e2 < 4.5)

# Quadratic approximation beats linear / 二次近似优于线性
check("sin quad", abs((0.5 - 0.5 ** 3 / 6) - math.sin(0.5)) < abs(0.5 - math.sin(0.5)))
check("exp quad", abs((1 + 0.1 + 0.005) - math.exp(0.1)) < 2e-4)

# Newton for sqrt(2): quadratic convergence / 牛顿法求 sqrt2
x = 1.5
errors = []
for _ in range(4):
    errors.append(abs(x - math.sqrt(2)))
    x = x - (x * x - 2) / (2 * x)
check("newton sqrt2", approx(x, math.sqrt(2), 1e-12))
check("newton error squares", errors[2] < errors[1] ** 2 * 2 and errors[3] < 1e-9)

print(f"{passed} passed, {len(failed)} failed: {failed}")
assert not failed
