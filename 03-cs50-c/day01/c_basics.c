// Module 3 Day 1: CS50 C basics — types, conditionals, loops, functions.
// Also syncs Xiaoyou's affective-computing track: a tiny emotion-cue scorer.
#include <stdio.h>
#include <string.h>
#include <assert.h>

static int collatz_steps(int n) {
    int steps = 0;
    while (n != 1) { n = (n % 2 == 0) ? n / 2 : 3 * n + 1; steps++; }
    return steps;
}

static int digit_sum(int n) {
    int s = 0;
    while (n > 0) { s += n % 10; n /= 10; }
    return s;
}

static int is_prime(int n) {
    if (n < 2) return 0;
    for (int d = 2; d * d <= n; d++) if (n % d == 0) return 0;
    return 1;
}

// Affective cue scorer: +1 warm word, -1 cold word (HCI/emotion sync).
static int emotion_score(const char *words[], int count) {
    const char *warm[] = {"love", "happy", "thanks", "great"};
    const char *cold[] = {"angry", "sad", "hate", "bad"};
    int score = 0;
    for (int i = 0; i < count; i++) {
        for (int j = 0; j < 4; j++) {
            if (strcmp(words[i], warm[j]) == 0) score++;
            if (strcmp(words[i], cold[j]) == 0) score--;
        }
    }
    return score;
}

int main(void) {
    int passed = 0, total = 0;
    #define CHECK(expr) do { total++; assert(expr); passed++; } while (0)
    CHECK(collatz_steps(1) == 0);
    CHECK(collatz_steps(6) == 8);          // 6,3,10,5,16,8,4,2,1
    CHECK(collatz_steps(27) == 111);
    CHECK(digit_sum(12345) == 15);
    CHECK(digit_sum(0) == 0);
    CHECK(is_prime(2) == 1);
    CHECK(is_prime(97) == 1);
    CHECK(is_prime(91) == 0);              // 7*13
    CHECK(is_prime(1) == 0);
    const char *msg1[] = {"love", "thanks", "great"};
    const char *msg2[] = {"sad", "angry", "happy"};
    const char *msg3[] = {"hello", "world"};
    CHECK(emotion_score(msg1, 3) == 3);
    CHECK(emotion_score(msg2, 3) == -1);
    CHECK(emotion_score(msg3, 2) == 0);
    printf("c_basics: %d/%d passed\n", passed, total);
    return 0;
}
