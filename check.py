"""Finite checks of a two-piece counterexample and local conditions. No probability estimates."""
from fractions import Fraction as Q
def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]
for r in (32,128,512,2048,8192):
    n=2*r
    # x is twice the coordinate in the manuscript. Regression space is unchanged.
    x=[2*i+1-2*r for i in range(n)]
    y=[100*((1 if u>0 else -1)*r+abs(u)) for u in x]
    for j,a in enumerate((1,-3,3)):
        y[r+j]+=r*a
    accum=[(0,)*5]
    for u,v in zip(x,y):
        accum.append(tuple(c+d for c,d in zip(accum[-1],(u,v,u*v,u*u,v*v))))
    def cost(i,j):
        a,b,c,d,e=[h-l for h,l in zip(accum[j],accum[i])]
        m=j-i
        if m<=2:return Q(0)
        return Q((m*e-b*b)*(m*d-a*a)-(m*c-a*b)**2,m*(m*d-a*a)*(100*r)**2)
    split=[cost(0,i)+cost(i,n) for i in range(1,n)]
    at=split.pop(r-1)
    assert at<=Q(19,10000) and min(split)>Q(1,2)
    assert Q(1,2)+at<min(Q(3,4),cost(0,n)+Q(1,4))
    a,b,c,d,e=accum[-1]
    assert a==0
    z=[(y[r+j]-Q(b,n)-x[r+j]*Q(c,d))/r for j in range(3)]
    p=[(sum(z[:i]),sum((j+1)*v for j,v in enumerate(z[:i]))) for i in (1,2,3)]
    inside=all(cross(p[i-1],p[i])<0 for i in range(3))
    if r>=2048:assert inside
    print('r',r,'central uniquely optimal; origin interior:',inside,'normalized moments',p)
