# Day 3 Hashing & Amortized Analysis / 哈希与摊还分析
- Chaining: load α=n/m, successful search ≈1+α/2 probes (measured 1.337 vs 1.350 at α=0.7); empty buckets ≈m·e^-α (489 vs 497). 链地址法负载因子决定期望探查。
- Universal hashing h_a(x)=((a·x) mod p) mod m: collision ≤1/m for any fixed pair (measured 0.00080 vs 0.001) — randomization defeats adversarial keys. 全域哈希用随机化防攻击键。
- Linear probing clusters: insert probes 2.047 > chaining 1.337 at α=0.7. 线性探查有主聚集。
- Amortized: doubling array total copies <2N (16383 at N=10000); potential Φ=2·size−cap gives amortized ≤3/append; binary counter flips ≤2N (1994/1000 increments); multipop stack O(n) total. 摊还看总账不看单次最坏。
