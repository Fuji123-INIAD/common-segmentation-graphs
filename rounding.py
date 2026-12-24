"""Stress the rounding allowance in the Gaussian construction.

A finite, high-precision diagnostic for degree zero. Each signal is stored in
six constant pieces. Scores are evaluated on boundary cuts, not on all integer
cut pairs. This checks the loss scale for this example, not a universal bound.
"""
from decimal import Decimal as D, localcontext
from itertools import combinations

def sample(exponent):
    m=2**exponent
    n=m*m
    L=1+2*exponent
    h=m//(2*L*L)
    p=m+h
    i=2*p
    v=i+m
    assert h>=1 and m<=p<m+m//(L*L)
    rt=D(2).sqrt()
    cuts=[0,h,p,i,v-1,v,n]
    sums=[D(0),D(h).sqrt()/4,D(p).sqrt(),D(0),D(0),rt,rt]
    def score(a,b):
        return (sums[b]-sums[a])**2/(cuts[b]-cuts[a])
    best=max((score(0,a)+score(a,b)+score(b,6),a,b)
             for a,b in combinations(range(1,6),2))
    assert best[1:]==(2,3)
    assert abs(best[0]-2-D(2)/(n-i)) < D('1e-115')
    # The last m positions of the left segment form the rounded suffix.
    avg=rt/n
    suffix=(D(p).sqrt()-D(h).sqrt()/4-m*avg)**2/m
    middle=(-D(p).sqrt()-p*avg)**2/p
    # All eligible lengths ell >= 2*m contain the spike. Their centered
    # score 2*(1-ell/n)^2/ell is decreasing on that range.
    right=(rt-2*m*avg)**2/(2*m)
    spike=(rt-avg)**2
    deficit=spike-suffix-middle-right
    assert D('0.3') < L*deficit < D('0.37')
    print(exponent,L,format(deficit*L,'.7f'),format(deficit*L*L,'.7f'))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    with localcontext() as ctx:
        ctx.prec=180
        print('log2(m) L deficit*L deficit*L^2')
        for j in [32,64,96,128,192]:
            sample(j)
