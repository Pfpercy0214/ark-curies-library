import math
TSI=1360.8; c=299792458; AU=149597870700
N=36525/87.969; a=.38709927*AU; e=.20563593
p=a*(1-e*e); u=TSI/c; D=u*AU**2
m=math.pi/(180*3600*1000); q=10*m/(math.pi*N)
U=D/(q*p*p)
def delta(q,n):
    return -math.fsum(-math.expm1(-.5*math.log1p(q*(1+e*math.cos(2*math.pi*i/n))**2))*math.cos(2*math.pi*i/n) for i in range(n))*2*math.pi/n/e*N/m
analytic=-math.pi*q*N/m
numeric=delta(q,4096); coarse=delta(q,2048)
assert delta(0,4096)==0
assert abs(numeric/analytic-1)<1e-8
assert abs(coarse/numeric-1)<1e-12
assert abs(delta(100*q,4096))>10
assert q*(1+e)**2<1e-6
print(u,D,p,N,q,U,U*.5/TSI,-math.expm1(-.5*math.log1p(q*(1+e)**2)),u/U,U*(1/.9**2-1),-math.expm1(-.5*math.log1p(1e-9/U)),analytic,numeric,coarse,delta(100*q,4096))
