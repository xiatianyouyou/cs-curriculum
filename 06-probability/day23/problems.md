# Day23 Problems / 习题
1. MLM masking simulated on 100k tokens: 14.9% masked, 80/10/10 split verified — 15/15 in bert_gpt_pretraining.py.
2. Causal mask lower-triangular; GPT n-1 targets vs BERT 15% loss positions.
3. Perplexity exp(NLL) checks; BERT-base ~108.4M / GPT-2 small ~123.5M param hand-counts.
挂账：RoBERTa 去 NSP/动态掩码、scaling law，挂模块16/18。
