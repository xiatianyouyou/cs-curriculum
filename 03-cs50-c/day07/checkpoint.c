// Module 3 checkpoint: integrate arrays, pointers, structs, qsort,
// linked list, hash table, BST, trie, file IO on emotion words
// (syncs Xiaoyou affective computing).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>

typedef struct { char word[16]; int valence; int count; } Emotion;

static int cmp_valence(const void *a, const void *b) {
    return ((const Emotion *)a)->valence - ((const Emotion *)b)->valence;
}
// linked list of words seen
typedef struct Node { char word[16]; struct Node *next; } Node;
static Node *push(Node *h, const char *w) {
    Node *n = malloc(sizeof(Node));
    strcpy(n->word, w); n->next = h; return n;
}
static int list_len(Node *h) { int c = 0; for (; h; h = h->next) c++; return c; }
static void list_free(Node *h) { while (h) { Node *t = h->next; free(h); h = t; } }
// hash: djb2
static unsigned hash(const char *s) {
    unsigned h = 5381; while (*s) h = h * 33 + (unsigned char)*s++;
    return h;
}
// BST keyed by valence
typedef struct BNode { int v; struct BNode *l, *r; } BNode;
static BNode *bst_insert(BNode *t, int v) {
    if (!t) { BNode *n = malloc(sizeof(BNode)); n->v = v; n->l = n->r = NULL; return n; }
    if (v < t->v) t->l = bst_insert(t->l, v); else if (v > t->v) t->r = bst_insert(t->r, v);
    return t;
}
static void inorder(BNode *t, int *out, int *i) {
    if (!t) return;
    inorder(t->l, out, i); out[(*i)++] = t->v; inorder(t->r, out, i);
}
static void bst_free(BNode *t) { if (t) { bst_free(t->l); bst_free(t->r); free(t); } }
// trie over lowercase letters
typedef struct TNode { struct TNode *child[26]; bool end; } TNode;
static TNode *tnode(void) { TNode *n = calloc(1, sizeof(TNode)); return n; }
static void trie_insert(TNode *t, const char *w) {
    for (; *w; w++) { int i = *w - 'a'; if (!t->child[i]) t->child[i] = tnode(); t = t->child[i]; }
    t->end = true;
}
static bool trie_has(TNode *t, const char *w) {
    for (; *w; w++) { int i = *w - 'a'; if (!t->child[i]) return false; t = t->child[i]; }
    return t->end;
}
static void trie_free(TNode *t) {
    if (!t) return;
    for (int i = 0; i < 26; i++) trie_free(t->child[i]);
    free(t);
}

int main(void) {
    int pass = 0, total = 0;
    #define CHECK(cond) do { total++; if (cond) pass++; else printf("FAIL %d\n", total); } while (0)

    Emotion e[] = {{"joy",3,0},{"calm",2,0},{"sad",-3,0},{"care",2,0},{"fear",-2,0}};
    int n = 5;
    // count occurrences in a sentence (pointers + strcmp)
    const char *sent[] = {"joy","care","joy","sad","joy","calm"};
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < n; j++)
            if (strcmp(sent[i], e[j].word) == 0) e[j].count++;
    CHECK(e[0].count == 3);                 // joy x3
    CHECK(e[2].count == 1 && e[4].count == 0);
    int score = 0; for (int j = 0; j < n; j++) score += e[j].valence * e[j].count;
    CHECK(score == 3*3 + 2 + -3 + 2);       // 10
    // qsort by valence
    Emotion sorted[5]; memcpy(sorted, e, sizeof e);
    qsort(sorted, n, sizeof(Emotion), cmp_valence);
    CHECK(sorted[0].valence == -3 && sorted[4].valence == 3);
    // dynamic array growth (realloc)
    int cap = 2, len = 0; int *a = malloc(cap * sizeof(int));
    for (int i = 1; i <= 5; i++) { if (len == cap) { cap *= 2; a = realloc(a, cap * sizeof(int)); } a[len++] = i * i; }
    CHECK(len == 5 && a[4] == 25 && cap == 8);
    free(a);
    // linked list
    Node *h = NULL; h = push(h, "joy"); h = push(h, "sad"); h = push(h, "care");
    CHECK(list_len(h) == 3 && strcmp(h->word, "care") == 0);
    list_free(h);
    // hash buckets distinct-ish & deterministic
    CHECK(hash("joy") == hash("joy") && hash("joy") != hash("sad"));
    // BST inorder = sorted valences
    BNode *t = NULL; int vals[] = {3, -3, 2, -2, 0};
    for (int i = 0; i < 5; i++) t = bst_insert(t, vals[i]);
    int out[5], idx = 0; inorder(t, out, &idx);
    CHECK(idx == 5 && out[0] == -3 && out[2] == 0 && out[4] == 3);
    bst_free(t);
    // trie word vs prefix
    TNode *tr = tnode(); trie_insert(tr, "care"); trie_insert(tr, "calm");
    CHECK(trie_has(tr, "care") && trie_has(tr, "calm"));
    CHECK(!trie_has(tr, "car") && !trie_has(tr, "careful"));
    trie_free(tr);
    // file IO roundtrip
    FILE *f = fopen("/tmp/emotion_checkpoint.txt", "w");
    CHECK(f != NULL);
    if (f) { fprintf(f, "%s %d\n", "joy", 3); fclose(f); }
    f = fopen("/tmp/emotion_checkpoint.txt", "r");
    char w[16]; int v = 0;
    CHECK(f && fscanf(f, "%15s %d", w, &v) == 2 && strcmp(w, "joy") == 0 && v == 3);
    if (f) fclose(f);
    // string ownership: strdup copy independent
    char *copy = strdup(e[0].word); copy[0] = 'J';
    CHECK(strcmp(e[0].word, "joy") == 0 && strcmp(copy, "Joy") == 0);
    free(copy);

    printf("%d/%d passed\n", pass, total);
    return pass == total ? 0 : 1;
}
