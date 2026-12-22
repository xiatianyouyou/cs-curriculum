# Day 13 — Lecture 14 Integration by Parts / 分部积分
Formula: ∫u dv = uv − ∫v du (product rule in reverse). LIATE picks u: Log, Inverse trig, Algebraic, Trig, Exponential.
1. ∫x e^x dx = (x−1)e^x + C. u=x, dv=e^x dx.
2. ∫x sin x dx = −x cos x + sin x + C.
3. ∫ln x dx = x ln x − x + C. u=ln x, dv=dx (the trick).
4. ∫x² e^x dx = e^x(x²−2x+2)+C. Tabular / parts twice.
5. ∫e^x sin x dx = e^x(sin x−cos x)/2 + C. Cyclic: parts twice, solve for I.
6. Definite: ∫₀¹ x e^x dx = 1. ∫₀^π x sin x dx = π.
Partial fractions preview: 1/(x²−1)= (1/2)[1/(x−1)−1/(x+1)], integral (1/2)ln|(x−1)/(x+1)|.
Verify: by_parts.py numeric-derivative checks of antiderivatives + definite values. 12/12.
