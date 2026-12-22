# Module 3 Day 4 Problems (structs & file IO)
1. typedef struct Emotion (name/valence/arousal, sync Xiaoyou affective computing);
   -> through pointer mutates caller; struct assignment copies independently.
2. qsort array of structs by valence; heap array malloc/free/NULL.
3. Text IO fprintf/fscanf round-trip + EOF check; binary fwrite/fread round-trip;
   fopen failure returns NULL — check before use. Nested struct Report.
Verified: gcc -Wall -Wextra zero warnings, 12/12.
Key: struct bundles fields (padding may grow sizeof); every fopen checked, every fclose paired.
