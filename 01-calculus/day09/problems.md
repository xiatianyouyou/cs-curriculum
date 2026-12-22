# Day 9 — Lecture 10 related rates & mean value theorem / 相关变化率与中值定理
1. Balloon: V=4/3πr³, dV/dt=100, r=5 => dr/dt=100/(4π·25)=1/π≈0.318. 先写关系式再对 t 求导，代入数值放最后。
2. Ladder 5m, x²+y²=25, dx/dt=1, x=3,y=4 => dy/dt=−x/y·dx/dt=−3/4. 负号=下滑。
3. Cone tank r=h/2, V=πh³/12, dV/dt=2, h=4 => dh/dt=2/(πh²/4)=1/(2π)≈0.159.
4. Two cars: x=3t,y=4t, z=5t, dz/dt=5 (3-4-5). 一般式 z·dz/dt=x·dx/dt+y·dy/dt。
5. MVT: f=x³ on [0,2], 平均斜率 4, f'=3x²=4 => c=2/√3≈1.155∈(0,2)。罗尔是 f(a)=f(b) 特例。
6. MVT 推论: f'≡0⇒常数; f'>0⇒递增; |f'|≤M⇒|f(b)−f(a)|≤M|b−a|（Lipschitz）。sin 在 [0,π/2] 平均斜率 2/π，c=arccos(2/π)≈0.881。
Rule: related rates = 关系式→对 t 求导（链式）→最后代数；MVT 保证存在 c 使切线平行割线，条件连续+可导缺一不可（|x| 在 [-1,1] 反例）。
