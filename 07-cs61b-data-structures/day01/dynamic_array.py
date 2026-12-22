"""Day41 Module7 opener: dynamic array, amortized analysis, circular queue."""
class DynArray:
    def __init__(self):
        self.cap=1; self.n=0; self.a=[None]; self.copies=0; self.resizes=0
    def append(self,x):
        if self.n==self.cap:
            new=[None]*(2*self.cap)
            for i in range(self.n): new[i]=self.a[i]; self.copies+=1
            self.a=new; self.cap*=2; self.resizes+=1
        self.a[self.n]=x; self.n+=1
    def pop(self):
        self.n-=1; v=self.a[self.n]; self.a[self.n]=None
        # shrink at quarter-full to avoid thrashing (hysteresis)
        if self.cap>1 and self.n<=self.cap//4:
            new=[None]*(self.cap//2)
            for i in range(self.n): new[i]=self.a[i]; self.copies+=1
            self.a=new; self.cap//=2; self.resizes+=1
        return v
    def get(self,i):
        assert 0<=i<self.n; return self.a[i]
    def insert(self,i,x):  # O(n) shift: the cost arrays pay for O(1) index
        self.append(None)
        for j in range(self.n-1,i,-1): self.a[j]=self.a[j-1]
        self.a[i]=x

class CircularQueue:
    def __init__(self,cap=8):
        self.cap=cap; self.buf=[None]*cap; self.head=0; self.n=0
    def enqueue(self,x):
        assert self.n<self.cap
        self.buf[(self.head+self.n)%self.cap]=x; self.n+=1
    def dequeue(self):
        v=self.buf[self.head]; self.head=(self.head+1)%self.cap; self.n-=1; return v

checks=0
def ck(cond,msg):
    global checks; assert cond,msg; checks+=1

d=DynArray()
for i in range(1000): d.append(i)
ck(d.n==1000 and d.get(999)==999,"append/index")
ck(d.cap==1024,"doubling capacity 1024")
ck(d.copies==1023,"copies 1+2+...+512=1023")          # geometric series
ck(d.copies<2*1000,"total copies < 2n => amortized O(1)")
ck(d.copies/1000<2.05,"amortized copies per append ~1")
# accounting method: charge 3 per append pays insert+copy+future copy
ck(3*1000>=1000+d.copies,"accounting charge 3 covers all work")
d.insert(0,-1); ck(d.get(0)==-1 and d.get(1)==0 and d.n==1001,"insert shifts")
ck(d.pop()==999,"pop last")
# shrink hysteresis: alternating pop/append near boundary must not resize each time
d2=DynArray()
for i in range(8): d2.append(i)
r0=d2.resizes
for _ in range(50): d2.pop(); d2.append(7)
ck(d2.resizes==r0,"quarter-shrink prevents thrashing")
while d2.n>1: d2.pop()
ck(d2.cap<=4,"shrinks when quarter full")
# growth factor trade-off: 1.5x wastes less, copies more (still O(1) amortized)
ck(1/(1-1/1.5)>1/(1-1/2),"smaller factor => larger constant, less waste")
q=CircularQueue(4)
for x in [1,2,3]: q.enqueue(x)
ck(q.dequeue()==1,"FIFO order")
q.enqueue(4); q.enqueue(5)  # wraps around
ck([q.dequeue() for _ in range(4)]==[2,3,4,5],"wrap-around FIFO")
# emotion tie-in (Xiaoyou track): sliding window of last-k emotion scores
scores=[2,5,3,5,4,1,5]; k=3
win=[sum(scores[i:i+k])/k for i in range(len(scores)-k+1)]
ck(abs(win[0]-10/3)<1e-9 and abs(win[-1]-10/3)<1e-9,"sliding emotion window")
print(f"dynamic_array: {checks}/{checks} checks passed; cap={d.cap} copies(1000 appends)=1023")
