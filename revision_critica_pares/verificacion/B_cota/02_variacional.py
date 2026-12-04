"""Cotas inferiores variacionales de dc (1s). (i) Ritz con exponenciales r e^{-a r} (mpmath);
(ii) funcion de prueba de Gomes et al. 1994: psi=(e^{-ar}-e^{-br})/r+e^{-br}/(r+alpha), en el limite a->0."""
import mpmath as mp, numpy as np, json
from scipy.integrate import quad
from scipy.optimize import minimize, brentq
mp.mp.dps=80
DC=1.190612421060601
out={}
def Hmin(delta,alist):
    n=len(alist); H=mp.matrix(n,n); S=mp.matrix(n,n)
    d=mp.mpf(delta)
    for i in range(n):
        for j in range(n):
            s=alist[i]+alist[j]
            H[i,j]=alist[i]*alist[j]/s**3-1/(s+d)**2; S[i,j]=2/s**3
    E,_=mp.eigsy(S) ;
    # autovalor generalizado minimo via Cholesky
    L=mp.cholesky(S); Li=mp.inverse(L); M=Li*H*Li.T
    for i in range(n):
        for j in range(i): M[i,j]=M[j,i]=(M[i,j]+M[j,i])/2
    ev=mp.eigsy(M,eigvals_only=True)
    return min(ev)
def dritz(N,amin,amax):
    al=[mp.mpf(amin)*(mp.mpf(amax)/mp.mpf(amin))**(mp.mpf(i)/(N-1)) for i in range(N)]
    f=lambda d: float(Hmin(d,al))
    return brentq(f,1.0,1.1906125,xtol=1e-13)
res=[]
for N,amin,amax in [(12,1e-3,10),(12,1e-4,10),(16,1e-5,12),(20,1e-6,12),(24,1e-7,15),(30,1e-9,15)]:
    d=dritz(N,amin,amax); res.append((N,amin,amax,d,DC-d)); print('Ritz N=%d amin=%g amax=%g  delta(E=0)=%.10f  dc-d=%.3e'%(N,amin,amax,d,DC-d))
out['ritz_exponenciales']=res
# (ii) Gomes, a->0: u=1-e^{-br}+r e^{-br}/(r+al)
def Nfun(p,delta):
    b,al=p
    if b<=0 or al<=0: return 1e3
    u=lambda r: 1-np.exp(-b*r)+r*np.exp(-b*r)/(r+al)
    up=lambda r: b*np.exp(-b*r)+np.exp(-b*r)*(al/(r+al)**2-b*r/(r+al))
    f=lambda r: 0.5*up(r)**2-np.exp(-delta*r)*u(r)**2/r if r>0 else 0.0
    v=0
    for A,B in [(0,0.5),(0.5,3),(3,15),(15,80)]:
        v+=quad(f,A,B,epsabs=1e-14,epsrel=1e-13,limit=200)[0]
    return v
def Nmin(delta,x0=[1.0,1.0]):
    r=minimize(Nfun,x0,args=(delta,),method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-15,'maxiter':4000})
    return r.fun,r.x
for d in [1.19,1.1906,1.19061,1.190611,1.1906124]:
    v,x=Nmin(d); print('Gomes a->0: delta=%.7f  min N=%+.4e  b=%.5f alpha=%.5f'%(d,v,x[0],x[1]))
dg=brentq(lambda d: Nmin(d)[0],1.19,1.1906124,xtol=1e-12)
v,x=Nmin(dg)
print('Gomes: transicion de la funcion de prueba en delta=%.9f (publicado 1.19061074); b=%.6f alpha=%.6f; dc-d=%.3e'%(dg,x[0],x[1],DC-dg))
out['gomes_a0']={'delta_transicion':dg,'b':x[0],'alpha':x[1],'publicado':1.19061074,'dc_menos':DC-dg}
json.dump(out,open('02_variacional.json','w'),indent=1)
