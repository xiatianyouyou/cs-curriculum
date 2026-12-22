// Module 3 Day 3: pointers & strings deep dive (CS50 Week 4 Memory)
// Sync Xiaoyou HCI/affective computing: emotion lexicon lookup by pointer.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int passed = 0, total = 0;
#define CHECK(cond, name) do { total++; if (cond) { passed++; printf("ok %s\n", name); } \
    else printf("FAIL %s\n", name); } while (0)

static void swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }

static size_t my_strlen(const char *s) {
    const char *p = s;
    while (*p) p++;
    return (size_t)(p - s);          // pointer difference = length
}

static char *my_strcpy(char *dst, const char *src) {
    char *d = dst;
    while ((*d++ = *src++) != '\0') { }   // copy includes the '\0'
    return dst;
}

static int my_strcmp(const char *a, const char *b) {
    while (*a && *a == *b) { a++; b++; }
    return (unsigned char)*a - (unsigned char)*b;
}

static int count_char(const char *s, char c) {
    int n = 0;
    for (; *s; s++) if (*s == c) n++;
    return n;
}

static const char *my_strstr(const char *hay, const char *needle) {
    if (!*needle) return hay;
    for (const char *h = hay; *h; h++) {
        const char *a = h, *b = needle;
        while (*a && *b && *a == *b) { a++; b++; }
        if (!*b) return h;
    }
    return NULL;
}

static char *my_strdup(const char *s) {
    size_t n = my_strlen(s) + 1;    // +1 for '\0' — forgetting it overflows
    char *copy = malloc(n);
    if (copy) my_strcpy(copy, s);
    return copy;
}

static void set_value(int **pp, int v) { **pp = v; }  // pointer to pointer

static int parse_int(const char *s) {   // walk digits, build value
    int sign = 1, v = 0;
    if (*s == '-') { sign = -1; s++; }
    for (; *s >= '0' && *s <= '9'; s++) v = v * 10 + (*s - '0');
    return sign * v;
}

int main(void) {
    int x = 3, y = 7;
    swap(&x, &y);
    CHECK(x == 7 && y == 3, "swap through pointers changes caller");

    CHECK(my_strlen("emotion") == 7, "strlen by pointer difference");

    char buf[32];
    my_strcpy(buf, "warm");
    CHECK(strcmp(buf, "warm") == 0 && buf[4] == '\0', "strcpy copies terminator");

    CHECK(my_strcmp("calm", "calm") == 0 && my_strcmp("calm", "cold") < 0
          && my_strcmp("warm", "calm") > 0, "strcmp sign by first difference");

    CHECK(count_char("banana", 'a') == 3, "count char by pointer walk");

    const char *msg = "feeling very calm today";
    const char *hit = my_strstr(msg, "calm");
    CHECK(hit != NULL && hit - msg == 13, "strstr returns offset pointer");
    CHECK(my_strstr(msg, "angry") == NULL, "strstr miss returns NULL");

    char *copy = my_strdup("gentle");
    int dup_ok = copy != NULL && strcmp(copy, "gentle") == 0;
    if (copy) copy[0] = 'G';
    CHECK(dup_ok && copy[0] == 'G', "strdup heap copy is independently mutable");
    free(copy); copy = NULL;
    CHECK(copy == NULL, "free then NULL, no dangling pointer");

    int score = 0; int *sp = &score;
    set_value(&sp, 42);
    CHECK(score == 42, "pointer-to-pointer writes through two hops");

    // Emotion lexicon: array of char* — swapping entries swaps pointers only.
    const char *lex[] = {"angry", "calm", "joyful", "sad"};
    const char *tmp = lex[0]; lex[0] = lex[1]; lex[1] = tmp;
    CHECK(strcmp(lex[0], "calm") == 0 && strcmp(lex[1], "angry") == 0,
          "string array swap moves pointers, not bytes");

    int found = -1;
    for (int i = 0; i < 4; i++) if (my_strcmp(lex[i], "joyful") == 0) found = i;
    CHECK(found == 2, "emotion lexicon lookup by pointer compare");

    CHECK(parse_int("-128") == -128 && parse_int("2026") == 2026,
          "parse int by digit walk");

    printf("PASS %d/%d\n", passed, total);
    return passed == total ? 0 : 1;
}
