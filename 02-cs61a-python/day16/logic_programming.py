"""Day16 CP 4.4/4.5 logic programming: unification + backtracking query.
Facts/rules as data; query searches for bindings (declarative: say what, engine finds how).
Affective sync: emotion rules (smile+slow speech -> calm) queried the same way."""

# --- unification with variables '?x' ---
def is_var(x): return isinstance(x,str) and x.startswith('?')
def unify(a,b,env=None):
    env=dict(env or {})
    a=walk(a,env); b=walk(b,env)
    if a==b: return env
    if is_var(a): env[a]=b; return env
    if is_var(b): env[b]=a; return env
    if isinstance(a,tuple) and isinstance(b,tuple) and len(a)==len(b):
        for x,y in zip(a,b):
            env=unify(x,y,env)
            if env is None: return None
        return env
    return None
def walk(x,env):
    while is_var(x) and x in env: x=env[x]
    return x

# --- tiny logic engine: facts + rules, DFS backtracking ---
FACTS=[('parent','ann','bob'),('parent','bob','cid'),('parent','bob','dan'),
       ('parent','cid','eve'),
       ('cue','smile'),('cue','slow_speech'),('cue','loud_voice')]
RULES=[(('grandparent','?x','?z'),[('parent','?x','?y'),('parent','?y','?z')]),
       (('ancestor','?x','?z'),[('parent','?x','?z')]),
       (('ancestor','?x','?z'),[('parent','?x','?y'),('ancestor','?y','?z')]),
       (('calm',),[('cue','smile'),('cue','slow_speech')])]
_counter=[0]
def rename(term):
    _counter[0]+=1; s=f"#{_counter[0]}"
    def r(t):
        if is_var(t): return t+s
        if isinstance(t,tuple): return tuple(r(e) for e in t)
        return t
    return r(term)
def solve(goals,env=None):
    env=env or {}
    if not goals: yield env; return
    goal,*rest=goals
    for fact in FACTS:
        e=unify(goal,fact,env)
        if e is not None: yield from solve(rest,e)
    for head,body in RULES:
        head_r,body_r=rename((head,tuple(body)))
        e=unify(goal,head_r,env)
        if e is not None: yield from solve(list(body_r)+rest,e)
def query(goal,*vars_):
    out=[]
    for env in solve([goal]):
        out.append(tuple(walk(v,env) for v in vars_))
    return out

checks=[]
def ck(name,cond):
    checks.append(bool(cond)); print(name,"OK" if cond else "FAIL")

ck("unify var", unify(('parent','?x','bob'),('parent','ann','bob'))=={'?x':'ann'})
ck("unify clash", unify(('parent','ann','bob'),('parent','cid','bob')) is None)
ck("unify nested", unify(('f',('g','?x')),('f',('g',3)))=={'?x':3})
ck("children of bob", sorted(query(('parent','bob','?c'),'?c'))==[('cid',),('dan',)])
ck("grandparent ann", sorted(query(('grandparent','ann','?g'),'?g'))==[('cid',),('dan',)])
ck("ancestors of eve", sorted(query(('ancestor','?a','eve'),'?a'))==[('ann',),('bob',),('cid',)])
ck("descendants of ann", sorted(set(query(('ancestor','ann','?d'),'?d')))==[('bob',),('cid',),('dan',),('eve',)])
ck("calm rule fires", len(list(solve([('calm',)])))==1)
ck("no false fact", query(('parent','eve','?c'),'?c')==[])
ck("join two goals", sorted(query(('parent','?x','?y'),'?x'))==[('ann',),('bob',),('bob',),('cid',)])
print(f"{sum(checks)}/{len(checks)} pass"); assert all(checks)
