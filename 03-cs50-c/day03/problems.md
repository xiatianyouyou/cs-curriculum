# Module 3 Day 3 Problems (pointers & strings deep dive)
1. swap via int* changes caller; pointer difference gives strlen.
2. Hand-write strcpy (copy '\0' too), strcmp (sign of first difference),
   count_char, strstr (return offset pointer / NULL on miss).
3. strdup: malloc(strlen+1), independent heap copy, free then NULL.
4. Pointer-to-pointer write; char* array swap moves pointers not bytes;
   emotion lexicon lookup (sync Xiaoyou affective computing); parse_int walk.
Verified: gcc -Wall -Wextra zero warnings, 13/13.
Key: strings are char* + '\0' convention; every heap copy owns its bytes.
