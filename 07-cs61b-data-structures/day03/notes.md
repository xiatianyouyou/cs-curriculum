# Module 7 Day 3 — Hash tables / 哈希表
- HashMap = array of buckets + hash(key) % capacity picks the bucket; collisions share a bucket as a chain (separate chaining). / 哈希表是桶数组加哈希取模定位，冲突同桶成链（拉链法）。
- Average O(1) put/get/remove only while load factor (size/capacity) stays bounded; past 0.75 we double capacity and rehash everything, amortized O(1) per insert like dynamic array. / 平均 O(1) 靠装载因子有界；超 0.75 扩容一倍全表重哈希，均摊 O(1)。
- Worst case O(n): if all keys collide (0, 8, 16 at capacity 8) the table degenerates to one linked list — hash quality is the whole game. / 最坏 O(n)：全冲突就退化成一条链表，哈希质量决定一切。
- Overwrite must search the chain first (same key replaces, size unchanged); remove raises KeyError on missing key instead of silently doing nothing. / 覆盖先查链、同键替换不增 size；删不存在的键报错不装没事。
- Evidence: hash_table.py 14/14 (overwrite, collision chain 3, 100 inserts resize to >=128 with load <=0.75 and max chain <=4, 200 string keys delete half).
