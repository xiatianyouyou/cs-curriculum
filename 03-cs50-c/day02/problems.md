# Module 3 Day 2 Problems (arrays & memory intro)
1. Emotion-score array stats: sum/max over int scores[]; length via sizeof ratio (verified 12/12).
2. Pointer arithmetic: *(a+i) == a[i]; array name decays to pointer to first element.
3. Bubble sort in place through a pointer parameter — caller sees the change.
4. Manual strlen/reverse by walking to '\0'; heap array via malloc/free, NULL after free.
Key: C arrays don't know their length — pass n explicitly; every malloc needs one free.
