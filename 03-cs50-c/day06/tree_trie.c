#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>

/* BST: left < node < right. Trie: one node per letter, end flag marks a word. */
typedef struct BST { int val; struct BST *l, *r; } BST;
static BST *bst_insert(BST *t, int v) {
    if (!t) { BST *n = malloc(sizeof *n); n->val = v; n->l = n->r = NULL; return n; }
    if (v < t->val) t->l = bst_insert(t->l, v);
    else if (v > t->val) t->r = bst_insert(t->r, v);
    return t;
}
static bool bst_has(BST *t, int v) {
    if (!t) return false;
    if (v == t->val) return true;
    return bst_has(v < t->val ? t->l : t->r, v);
}
static int bst_height(BST *t) {
    if (!t) return 0;
    int a = bst_height(t->l), b = bst_height(t->r);
    return 1 + (a > b ? a : b);
}
static void bst_inorder(BST *t, int *out, int *i) {
    if (!t) return;
    bst_inorder(t->l, out, i); out[(*i)++] = t->val; bst_inorder(t->r, out, i);
}
static void bst_free(BST *t) { if (t) { bst_free(t->l); bst_free(t->r); free(t); } }

typedef struct Trie { struct Trie *next[26]; bool end; } Trie;
static Trie *trie_new(void) { Trie *n = calloc(1, sizeof *n); return n; }
static void trie_insert(Trie *t, const char *s) {
    for (; *s; s++) {
        int k = *s - 'a';
        if (!t->next[k]) t->next[k] = trie_new();
        t = t->next[k];
    }
    t->end = true;
}
static Trie *trie_walk(Trie *t, const char *s) {
    for (; *s && t; s++) t = t->next[*s - 'a'];
    return t;
}
static bool trie_has(Trie *t, const char *s) { Trie *n = trie_walk(t, s); return n && n->end; }
static bool trie_prefix(Trie *t, const char *s) { return trie_walk(t, s) != NULL; }
static void trie_free(Trie *t) {
    if (!t) return;
    for (int i = 0; i < 26; i++) trie_free(t->next[i]);
    free(t);
}

int main(void) {
    int pass = 0, total = 0;
#define CHECK(cond) do { total++; if (cond) pass++; else printf("FAIL %d\n", total); } while (0)
    BST *t = NULL;
    int vals[] = {5, 3, 8, 1, 4, 7, 9};
    for (int i = 0; i < 7; i++) t = bst_insert(t, vals[i]);
    CHECK(bst_has(t, 4));
    CHECK(!bst_has(t, 6));
    CHECK(t->val == 5);
    CHECK(bst_height(t) == 3);
    int out[7], idx = 0; bst_inorder(t, out, &idx);
    CHECK(idx == 7 && out[0] == 1 && out[6] == 9);
    CHECK(out[1] == 3 && out[2] == 4 && out[3] == 5);
    /* degenerate (sorted insert) height = n: balance matters */
    BST *d = NULL; for (int i = 1; i <= 4; i++) d = bst_insert(d, i);
    CHECK(bst_height(d) == 4);

    Trie *tr = trie_new();
    /* emotion words, syncing Xiaoyou's affective-computing track */
    trie_insert(tr, "joy"); trie_insert(tr, "calm");
    trie_insert(tr, "sad"); trie_insert(tr, "care");
    CHECK(trie_has(tr, "joy"));
    CHECK(trie_has(tr, "care"));
    CHECK(!trie_has(tr, "car"));      /* prefix alone is not a word */
    CHECK(trie_prefix(tr, "ca"));     /* but it is a live prefix */
    CHECK(!trie_prefix(tr, "angry")); /* never inserted */
    printf("%d/%d passed\n", pass, total);
    bst_free(t); bst_free(d); trie_free(tr);
    return pass == total ? 0 : 1;
}
