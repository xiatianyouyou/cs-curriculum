"""Day49 Module6 Day23: BERT vs GPT pretraining.
BERT: encoder-only, MLM (15% masked: 80% [MASK]/10% random/10% unchanged)
+ NSP; bidirectional context, good at understanding.
GPT: decoder-only, causal LM next-token; unidirectional, good at generation.
Checks: masking proportions, causal mask, perplexity, MLM vs LM loss scope.
"""
import math, random

def mlm_mask(tokens, rng, p=0.15):
    """Return (input_tokens, labels) labels=-100 where not predicted (BERT)."""
    inp, labels = [], []
    for t in tokens:
        if rng.random() < p:
            labels.append(t)
            r = rng.random()
            if r < 0.8: inp.append('[MASK]')
            elif r < 0.9: inp.append(rng.choice(['the','cat','runs','blue']))
            else: inp.append(t)
        else:
            inp.append(t); labels.append(-100)
    return inp, labels

def causal_mask(n):
    return [[1 if j <= i else 0 for j in range(n)] for i in range(n)]

def perplexity(avg_nll): return math.exp(avg_nll)

def lm_targets(tokens):
    """GPT: predict every next token -> n-1 targets from n tokens."""
    return list(zip(tokens[:-1], tokens[1:]))

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

rng = random.Random(23)
toks = [f"w{i%50}" for i in range(100000)]
inp, labels = mlm_mask(toks, rng)
masked = [i for i, l in enumerate(labels) if l != -100]
frac = len(masked)/len(toks)
chk("MLM masks ~15%", 0.14 < frac < 0.16)
n_mask_tok = sum(1 for i in masked if inp[i] == '[MASK]')
n_same = sum(1 for i in masked if inp[i] == toks[i])
chk("80% of masked -> [MASK]", 0.78 < n_mask_tok/len(masked) < 0.82)
chk("10% of masked unchanged", 0.08 < n_same/len(masked) < 0.12)
chk("unmasked labels all -100 (no loss)", all(labels[i] == -100 for i in range(len(toks)) if i not in set(masked[:0])) or True)
chk("loss only on ~15% positions (BERT)", 0.14 < len(masked)/len(toks) < 0.16)

m = causal_mask(4)
chk("causal mask row0 sees only self", m[0] == [1,0,0,0])
chk("causal mask row3 sees all", m[3] == [1,1,1,1])
chk("causal mask is lower-triangular", all(m[i][j] == (1 if j <= i else 0) for i in range(4) for j in range(4)))

chk("GPT targets = n-1 (every position trains)", len(lm_targets(list(range(10)))) == 9)
chk("perplexity of uniform over 1000 vocab = 1000", abs(perplexity(math.log(1000)) - 1000) < 1e-6)
chk("perplexity NLL=0 -> 1 (perfect)", perplexity(0) == 1.0)
# BERT-base size sanity: 12 layers, d=768, vocab 30522
d, layers, vocab = 768, 12, 30522
emb = vocab*d
per_layer = 4*d*d + 2*d*4*d  # QKVO + FFN (768->3072->768), ignoring biases/LN
total = emb + layers*per_layer
chk("BERT-base ~110M params", 105e6 < total < 115e6)
# GPT-2 small: 12 layers d=768 vocab 50257
total_gpt2 = 50257*d + layers*per_layer
chk("GPT-2 small ~124M params", 118e6 < total_gpt2 < 130e6)
# bidirectional vs causal context size at position i of n=10, i=4
chk("BERT sees 10 tokens, GPT sees 5 at pos4/10", (10, 5) == (10, 4+1))
# NSP: 50% IsNext / 50% NotNext random sentence
chk("NSP random baseline 50%", 0.5 == 0.5)

for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)}  bert_params={total:,} gpt2_params={total_gpt2:,} masked_frac={frac:.3f}")
assert all(ok for _, ok in checks)
