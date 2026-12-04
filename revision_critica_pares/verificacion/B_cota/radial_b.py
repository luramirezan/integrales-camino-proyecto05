"""Solucionador radial propio (agente B): disparo con energia, onda s, Yukawa V=-exp(-d r)/r.
Integra u''=2(V-E)u de r0 a rm (DOP853) y empalma con la solucion libre exacta que se anula en R."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from functools import lru_cache
RM=45.0; R0=1e-5

@lru_cache(maxsize=200000)
def ulog(d,E,rm=RM):
    """devuelve (u,u') en rm"""
    def f(r,y): return [y[1], 2.0*(-np.exp(-d*r)/r-E)*y[0]]
    a3=(1.0+d-E)/3.0
    y0=[R0-R0**2+a3*R0**3, 1-2*R0+3*a3*R0**2]
    s=solve_ivp(f,[R0,rm],y0,method='DOP853',rtol=1e-13,atol=1e-18)
    return s.y[0,-1],s.y[1,-1]

def fbox(E,d,R):
    """cero <=> u(R)=0. u_ext = sin(k(r-R))/k (E>0) o sinh(kap(r-R))/kap (E<0)"""
    if R<=RM: return ulog(d,E,float(R))[0]
    u,up=ulog(d,E); L=RM-R
    if E>0:
        k=np.sqrt(2*E); return up*np.sin(k*L)/k-u*np.cos(k*L)
    elif E<0:
        k=np.sqrt(-2*E); x=k*L  # L<0 ; escalar por exp para evitar desborde
        return up*np.tanh(x)/k-u
    else:
        return up*L-u

def E0box(d,R):
    """nivel mas bajo de la caja R (sin nodos): primera raiz en E subiendo desde abajo."""
    # cota superior: nivel libre con desfase nulo, k=pi/R  -> E=pi^2/(2R^2) esta por encima del 1er nivel (potencial atractivo)
    Eup=np.pi**2/(2*R**2)
    Elo=-0.6
    # f(Elo) y f(Eup) deben tener signo opuesto y solo una raiz debajo de Eup
    # barrido grueso para aislar la primera raiz desde abajo
    fa=fbox(Elo,d,R)
    # buscar con brentq en [Emin,Eup]; para delta cerca del umbral el nivel esta en (-1e-2, Eup)
    Es=np.concatenate([[-0.6,-0.3,-0.1,-0.03,-0.01,-1e-3,-1e-4,-1e-5,-1e-6,-1e-7],np.linspace(0,Eup,9)[0:]])
    prev=Es[0]; fp=fbox(prev,d,R)
    for e in Es[1:]:
        fe=fbox(e,d,R)
        if fp*fe<0:
            return brentq(fbox,prev,e,args=(d,R),xtol=1e-18,rtol=1e-15)
        prev,fp=e,fe
    raise RuntimeError('sin raiz %g %g'%(d,R))

def yv(d,R,Rnom=None):
    Rn=R if Rnom is None else Rnom
    return 2*Rn**2*E0box(d,R)/np.pi**2

def cruce(R1,R2,lo=1.0,hi=1.4,cw=0.0):
    """cruce de y entre cajas R1,R2. cw: pared real en R+cw, y con R nominal."""
    g=lambda d: yv(d,R1+cw,R1)-yv(d,R2+cw,R2)
    return brentq(g,lo,hi,xtol=1e-13,rtol=1e-14)

def dc_cero():
    g=lambda d: ulog(d,0.0,60.0)[1]
    return brentq(g,1.1,1.3,xtol=1e-15,rtol=1e-15)
