# Day 14 problems — Lecture 15 (route numbering): partial fractions & improper integrals

1. ∫(4x−2)/((x−1)(x+2)) dx — cover-up: A=2/3 (x=1), B=10/3 (x=−2)
   → (2/3)ln|x−1| + (10/3)ln|x+2| + C.
2. ∫dx/(x²−1) = (1/2)ln|(x−1)/(x+1)| + C.  (A=1/2 at x=1, B=−1/2 at x=−1)
3. Long division first (deg num ≥ deg den): ∫x²/(x−1) dx, x²/(x−1)=x+1+1/(x−1)
   → x²/2 + x + ln|x−1| + C.
4. Repeated factor: 1/(x(x−1)²) = 1/x − 1/(x−1) + 1/(x−1)²
   → ln|x| − ln|x−1| − 1/(x−1) + C. (cover-up gives A,C; B from x² coefficient)
5. Irreducible quadratic: ∫(2x+1)/(x²+1) dx = ln(x²+1) + arctan x + C
   (split: derivative-of-denominator part → ln, constant part → arctan).
6. Improper integrals are limits: ∫₁^∞ dx/x² = 1 (converges),
   ∫₁^∞ dx/x diverges (ln), ∫₀¹ dx/√x = 2 (singularity, still converges).
   p-test: ∫₁^∞ x^(−p) converges iff p>1; ∫₀¹ x^(−p) converges iff p<1.

Verification: `partial_fractions.py` — derivative checks + Simpson numeric
integration + improper-integral limits, 12/12.
