from math import comb
from itertools import accumulate
from functools import cache

def layer(r):
    return sum((-1)**j*comb(24,j)*comb(r-64*j+23,23)
               for j in range(r//64+1))
print('flex',layer(452),layer(456),flush=True)

# Sorting: track slack 4*cost - rank. Pack coefficients in base 2^152.
K=152
mask=(1<<(94*K))-1
@cache
def sorted_counts(n,h,b):
    if not n or not h or not b: return (1,1)
    total,poly=0,0
    for l in range(min(n,4*b)+1):
        c=(l+3)//4
        a,p=sorted_counts(l,h-1,b-c)
        total+=comb(n,l)*a
        poly+=comb(n,l)*(p<<(K*(4*c-l)))
    return total,poly&mask
print("projection",sorted_counts(23,63,134)[0])
print('sorted layer',sum(((sorted_counts(24,63,b)[1]-sorted_counts(24,63,b-1)[1])>>(K*(4*b-471)))% (1<<K)
    for b in range(118,142)),flush=True)
sorted_counts.cache_clear()

# Convolve with 1 + ... + z^d by a sliding window.
def extend(v,d):
    w=list(accumulate(v+[0]*d))
    for i in range(len(w)-1,d,-1): w[i]-=w[i-d-1]
    return w

def fixed(center):
    limit=218 if center else 219
    rows={0:[1]}
    for g in range(5 if center else 6):
        out={}
        for b,v in rows.items():
            for t in range(min(63,limit-b)+1):
                row=out.setdefault(b+t,[0]*((6 if center else 4)*(b+t)+1))
                if center:
                    # j earlier coordinates, doubled centered exponents
                    for j in range(4 if t else 1):
                        w=v
                        for i in range(3):
                            d=t-(i<j)
                            # multiply by 1+z^2+...+z^(2d)
                            u=extend(w,d*2+1)
                            w=[0]*(len(u)-1)
                            for k in range(len(w)): w[k]=u[k]-(w[k-1] if k else 0)
                        for k,a in enumerate(w,j): row[k]+=a
                else:
                    for d,sign in [(t,1),(t-1,-1)]:
                        if d<0: continue
                        w=v
                        for i in range(4): w=extend(w,d)
                        for k,a in enumerate(w): row[k]+=sign*a
        rows=out
    if not center:
        return sum(v[521] for v in rows.values() if len(v)>521)
    total=0
    for b,v in rows.items():
        d=min(63,limit-b)
        for i in range(4):
            u=extend(v,d*2+1)
            v=[0]*(len(u)-1)
            for k in range(len(v)): v[k]=u[k]-(v[k-1] if k else 0)
        m=3*b+4*d
        total+=v[m]+v[m+1]
    return total
print("box bound",fixed(True),flush=True)
print("fixed layer",fixed(False))
