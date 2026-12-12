import os,heapq
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
d=list(map(int,open(i+'/'+f,'rb').read().split()))
n,m=d[0],d[1];a=d[2:]
ans=-1
if n<=1:
    ans=0
elif m>n*16:
    # Dense graph: Prim with adjacency lists and a binary heap.
    g=[[] for _ in range(n)]
    for u,v,w in zip(a[0::3],a[1::3],a[2::3]):
        g[u].append((w,v));g[v].append((w,u))
    seen=bytearray(n);seen[0]=1;h=g[0][:]
    heapq.heapify(h);tot=0;cnt=1
    while h and cnt<n:
        w,v=heapq.heappop(h)
        if seen[v]:continue
        seen[v]=1;tot+=w;cnt+=1
        for e in g[v]:
            if not seen[e[1]]:heapq.heappush(h,e)
    if cnt==n:ans=tot
else:
    # Sparse graph: Kruskal over edges sorted by weight.
    e=sorted(zip(a[2::3],a[0::3],a[1::3]))
    p=list(range(n));sz=[1]*n;tot=0;cnt=0
    for w,u,v in e:
        while p[u]!=u:p[u]=p[p[u]];u=p[u]
        while p[v]!=v:p[v]=p[p[v]];v=p[v]
        if u!=v:
            if sz[u]<sz[v]:u,v=v,u
            p[v]=u;sz[u]+=sz[v];tot+=w;cnt+=1
            if cnt==n-1:break
    if cnt==n-1:ans=tot
os.makedirs(o,exist_ok=1)
open(o+'/'+f[:-3]+'.out','w').write(str(ans)+'\n')
