# Problems — Module 7 Day 3
1. Why does resizing keep inserts amortized O(1)? (Doubling: total rehash work over n inserts is O(n), same argument as dynamic array day01.)
2. Keys 0,8,16 collide at capacity 8. After resize to 32, which buckets? (0, 8, 16 — separated; resize spreads keys whose hash differs in higher bits.)
3. Why must put search the chain before appending? (Duplicate keys would make get ambiguous and size wrong.)
4. When is a hash table worse than a balanced BST? (Need ordered iteration / range queries; adversarial collisions; memory overhead.)
All verified in hash_table.py 14/14.
