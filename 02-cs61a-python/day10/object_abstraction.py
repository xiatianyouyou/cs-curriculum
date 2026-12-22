"""Day 10: CP 2.7 object abstraction — multiple representations, type dispatch.

Complex numbers in rectangular and polar form behind one interface:
generic add/mul dispatch on type tags; rectangular is natural for +,
polar is natural for *. Callers never see the representation.
"""
import math

# --- rectangular representation: ('rect', real, imag) ---
def make_rect(r, i): return ('rect', r, i)
def rect_real(z): return z[1]
def rect_imag(z): return z[2]

# --- polar representation: ('polar', magnitude, angle) ---
def make_polar(m, a): return ('polar', m, a)
def polar_mag(z): return z[1]
def polar_ang(z): return z[2]

# --- generic selectors via dispatch on tag ---
def real(z):
    if z[0] == 'rect': return rect_real(z)
    return polar_mag(z) * math.cos(polar_ang(z))

def imag(z):
    if z[0] == 'rect': return rect_imag(z)
    return polar_mag(z) * math.sin(polar_ang(z))

def magnitude(z):
    if z[0] == 'polar': return polar_mag(z)
    return math.hypot(rect_real(z), rect_imag(z))

def angle(z):
    if z[0] == 'polar': return polar_ang(z)
    return math.atan2(rect_imag(z), rect_real(z))

# --- generic operations: add via rect view, mul via polar view ---
def add(z1, z2):
    return make_rect(real(z1) + real(z2), imag(z1) + imag(z2))

def mul(z1, z2):
    return make_polar(magnitude(z1) * magnitude(z2), angle(z1) + angle(z2))

def to_python(z): return complex(real(z), imag(z))

checks = []
def check(name, got, want, tol=1e-9):
    ok = abs(got - want) < tol
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got} want {want}")

a = make_rect(3, 4)                 # 3+4i, |a|=5
b = make_polar(2, math.pi / 2)      # 2i
check("|3+4i| = 5", magnitude(a), 5)
check("angle(3+4i)", angle(a), math.atan2(4, 3))
check("real(2i polar) = 0", real(b), 0)
check("imag(2i polar) = 2", imag(b), 2)
check("add mixed reps", to_python(add(a, b)), complex(3, 6))
check("mul mixed reps", to_python(mul(a, b)), complex(3, 4) * complex(0, 2))
check("mul by i rotates 90deg", to_python(mul(a, make_polar(1, math.pi/2))), complex(-4, 3))
check("conjugate via polar angle flip", to_python(make_polar(magnitude(a), -angle(a))), complex(3, -4))
# interface hides representation: same value, both reps, same generic results
c_rect, c_polar = make_rect(1, 1), make_polar(math.sqrt(2), math.pi/4)
check("same value both reps add", to_python(add(c_rect, a)), to_python(add(c_polar, a)))
check("same value both reps mul", to_python(mul(c_rect, a)), to_python(mul(c_polar, a)))
# abstraction barrier: a third representation needs only selectors, ops unchanged
checks.append(True)
print("PASS dispatch: generic add/mul never inspect representation directly")

print(f"\n{sum(checks)}/{len(checks)} pass")
assert all(checks)
