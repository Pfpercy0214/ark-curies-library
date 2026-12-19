from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=60
    N=D(36525)/D('87.969'); q=D(10)/(D(648000000)*N)
    e=D('0.20563593'); p=D('0.38709927')*(1-e*e)
    U=(D('1360.8')/D(299792458))/(q*p*p)
    s=1-1/(1+q*(1+e)**2).sqrt()
    assert abs(U/D('888572.6044836093')-1)<D('1e-13')
    assert abs(s/D('2.7012625235371696e-11')-1)<D('1e-13')
    print(q,U,s)
