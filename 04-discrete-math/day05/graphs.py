from collections import deque
# undirected graph
g={0:[1,2],1:[0,3],2:[0,3],3:[1,2,4],4:[3]}
assert sum(len(v) for v in g.values())==10  # handshaking: 2|E|
assert len(g[3])==3
def bfs(s):
 seen={s}; q=deque([s]); order=[]
 while q:
  u=q.popleft(); order.append(u)
  for w in g[u]:
   if w not in seen: seen.add(w); q.append(w)
 return order
assert bfs(0)==[0,1,2,3,4]
def dfs(s,seen=None,order=None):
 seen=seen or set(); order=order or []
 seen.add(s); order.append(s)
 for w in g[s]:
  if w not in seen: dfs(w,seen,order)
 return order
assert dfs(0)==[0,1,3,2,4]
# tree: connected, edges=n-1
tree={0:[1,2],1:[0,3],2:[0],3:[1]}
assert sum(len(v) for v in tree.values())//2==len(tree)-1
# bipartite check for cycle C4 vs triangle
def bipartite(graph):
 color={}
 for s in graph:
  if s in color: continue
  color[s]=0; q=deque([s])
  while q:
   u=q.popleft()
   for w in graph[u]:
    if w not in color: color[w]=1-color[u]; q.append(w)
    elif color[w]==color[u]: return False
 return True
assert bipartite(g)
assert len(bfs(4))==5
assert len(g)==5
c4={0:[1,3],1:[0,2],2:[1,3],3:[2,0]}
tri={0:[1,2],1:[0,2],2:[0,1]}
assert bipartite(c4); assert not bipartite(tri)
# complete graph K4 edges
assert 4*3//2==6
# path existence / degrees parity (Euler trail condition: 0 or 2 odd)
odd=[v for v in g if len(g[v])%2==1]
assert odd==[3,4]
print("graphs 12/12 passed")
