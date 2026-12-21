"""Elliptical-pen stroker: skeleton (rounded polyline) -> clean, master-compatible outlines."""
import math, numpy as np
K=0.60   # corner tension (slightly super-elliptic, like Space Grotesk's o/n/g)
def _u(a,b):
    d=(b[0]-a[0],b[1]-a[1]); l=math.hypot(*d); return (d[0]/l,d[1]/l),l
def skeleton(nodes,closed=False,k=K):
    """-> list of ('l',p0,p1,dir) / ('c',p0,p1,p2,p3,d0,d1)"""
    N=[(n[0],n[1],(n[2] if isinstance(n[2],tuple) else (n[2],n[2])) if len(n)>2 else (0,0)) for n in nodes]
    n=len(N); E=n if closed else n-1
    edges=[_u(N[i],N[(i+1)%n]) for i in range(E)]
    f=[1.0]*n
    for i in range(E):
        j=(i+1)%n; s=N[i][2][1]+N[j][2][0]
        if s>edges[i][1]:
            q=edges[i][1]/s; f[i]=min(f[i],q); f[j]=min(f[j],q)
    segs=[]
    def cut(i):
        x,y,(ri,ro)=N[i]; ri*=f[i]; ro*=f[i]
        di=edges[(i-1)%E if closed else i-1][0]; do=edges[i%E][0]
        return (x-di[0]*ri,y-di[1]*ri),(x+do[0]*ro,y+do[1]*ro),di,do
    for i in range(E):
        j=(i+1)%n
        a=(N[i][0],N[i][1]) if (N[i][2]==(0,0)) else cut(i)[1]
        b=(N[j][0],N[j][1]) if (N[j][2]==(0,0)) else cut(j)[0]
        segs.append(('l',a,b,edges[i][0]))
        if N[j][2]!=(0,0):
            p0,p3,di,do=cut(j); c=(N[j][0],N[j][1])
            segs.append(('c',p0,(p0[0]+k*(c[0]-p0[0]),p0[1]+k*(c[1]-p0[1])),
                         (p3[0]+k*(c[0]-p3[0]),p3[1]+k*(c[1]-p3[1])),p3,di,do))
    return segs
def _off(d,a,b,side):
    nx,ny=-d[1]*side,d[0]*side; q=math.hypot(a*nx,b*ny); return (a*a*nx/q,b*b*ny/q)
def _add(p,o): return (p[0]+o[0],p[1]+o[1])
def _isect(p,d,q,e):
    c=d[0]*e[1]-d[1]*e[0]
    if abs(c)<1e-6: return None
    t=((q[0]-p[0])*e[1]-(q[1]-p[1])*e[0])/c
    return (p[0]+d[0]*t,p[1]+d[1]*t)
def _fit(seg,a,b,side):
    P=np.array(seg[1:5],float); d0,d1=np.array(seg[5]),np.array(seg[6])
    ts=np.linspace(0,1,25); pts=[]
    for t in ts:
        m=1-t; p=m**3*P[0]+3*m*m*t*P[1]+3*m*t*t*P[2]+t**3*P[3]
        d=3*(m*m*(P[1]-P[0])+2*m*t*(P[2]-P[1])+t*t*(P[3]-P[2])); d/=np.hypot(*d)
        pts.append(p+np.array(_off(d,a,b,side)))
    pts=np.array(pts); A,B=pts[0],pts[-1]
    # signed curvature consistency: if offset collapses, degenerate to straight-ish handles
    u=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; L=u[-1]
    if L<1e-6: return [tuple(A)]*4
    u/=L
    for _ in range(12):
        m=1-u; b1=3*m*m*u; b2=3*m*u*u
        base=np.outer(m**3+b1,A)+np.outer(b2+u**3,B)
        M=np.stack([np.outer(b1,d0).ravel(),np.outer(-b2,d1).ravel()],1)
        s,*_=np.linalg.lstsq(M,(pts-base).ravel(),rcond=None)
        C=[A,A+s[0]*d0,B-s[1]*d1,B]
        q=np.outer(m**3,C[0])+np.outer(b1,C[1])+np.outer(b2,C[2])+np.outer(u**3,C[3])
        dq=3*(np.outer(m*m,C[1]-C[0])+np.outer(2*m*u,C[2]-C[1])+np.outer(u*u,C[3]-C[2]))
        u=np.clip(u-((q-pts)*dq).sum(1)/np.maximum((dq**2).sum(1),1e-9),0,1); u[0]=0;u[-1]=1
    if np.dot(B-A,d0+d1)<0 or s[0]<0 or s[1]<0: C=[A,A,B,B]
    return [tuple(c) for c in C]
def _side(segs,a,b,side,closed):
    out=[]
    for s in segs:
        if s[0]=='l':
            o=_off(s[3],a,b,side); out.append(['l',_add(s[1],o),_add(s[2],o),s[3]])
        else: out.append(['c']+_fit(s,a,b,side))
    n=len(out)
    for i in range(n if closed else n-1):
        j=(i+1)%n
        if out[i][0]=='l' and out[j][0]=='l':
            p=_isect(out[i][1],out[i][3],out[j][1],out[j][3])
            if p: out[i][2]=p; out[j][1]=p
    return out
def _contour(side):
    """list of points: [start, ('l',p) | ('c',p1,p2,p3)...]"""
    c=[side[0][1]]
    for s in side:
        c.append(('l',s[2]) if s[0]=='l' else ('c',s[2],s[3],s[4]))
    return c
def rev(c):
    pts=[c[0]]+[s[-1] for s in c[1:]]; r=[pts[-1]]
    for i in range(len(c)-1,0,-1):
        s=c[i]; r.append(('l',pts[i-1]) if s[0]=='l' else ('c',s[2],s[1],pts[i-1]))
    return r
def stroke(nodes,v,h,closed=False,c0='b',c1='b',k=K):
    segs=skeleton(nodes,closed,k); a,b=v/2,h/2
    L=_side(segs,a,b,1,closed); R=_side(segs,a,b,-1,closed)
    if closed: 
        A,B=_contour(L),_contour(R)
        if abs(area(A))<abs(area(B)): A,B=B,A
        if area(A)>0:A=rev(A)
        if area(B)<0:B=rev(B)
        return [A,B]
    def cap(side,idx,pi,kind,P):
        s=side[idx]
        if kind!='b': s[pi]=_isect(s[pi],s[3],P,(1,0) if kind=='h' else (0,1))
    for S in(L,R):
        cap(S,0,1,c0,segs[0][1]); cap(S,-1,2,c1,segs[-1][2])
    A,B=_contour(L),rev(_contour(R))
    c=A+[('l',B[0])]+B[1:]
    return [rev(c) if area(c)>0 else c]
def area(c):
    pts=[c[0]]
    for s in c[1:]:
        if s[0]=='l': pts.append(s[1])
        else:
            p=pts[-1]
            for t in(.25,.5,.75,1):
                m=1-t; pts.append(tuple(m**3*p[i]+3*m*m*t*s[1][i]+3*m*t*t*s[2][i]+t**3*s[3][i] for i in(0,1)))
    return sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))/2
def circle(cx,cy,d):
    r=d/2;k=.5523*r
    return [(cx,cy-r),('c',(cx-k,cy-r),(cx-r,cy-k),(cx-r,cy)),('c',(cx-r,cy+k),(cx-k,cy+r),(cx,cy+r)),
            ('c',(cx+k,cy+r),(cx+r,cy+k),(cx+r,cy)),('c',(cx+r,cy-k),(cx+k,cy-r),(cx,cy-r))]
def xf(c,sx=1,sy=1,dx=0,dy=0):
    f=lambda p:(p[0]*sx+dx,p[1]*sy+dy)
    r=[f(c[0])]+[(s[0],)+tuple(f(p) for p in s[1:]) for s in c[1:]]
    return rev(r) if sx*sy<0 else r
