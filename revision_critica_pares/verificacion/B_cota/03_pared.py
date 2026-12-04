"""M6: desplazamiento del cruce por pared efectiva R+c_w (y calculado con R nominal)."""
import numpy as np, json
from radial_b import *
b=json.load(open('01_base.json')); dc=b['dc_energia_cero']; c=b['c']; re=b['r_e']; al=b['alpha_y']
bw=0.5826
cw2=bw*(4*np.sqrt(0.05)-np.sqrt(0.1))/3            # Richardson eps^2 con 0.1 y 0.05
x=np.array([0.2,0.1,0.05])**2; f=bw*np.sqrt([0.2,0.1,0.05])
cw3=np.polyfit(x,f,2)[-1]                           # a+b eps^2+c eps^4 con tres puntos
ch=-( (16*0.02-0.04)/15 )/2                         # -h/2 con Richardson orden 4 (h=0.04,0.02)
print('residuo c_w: 2 puntos',cw2,' 3 puntos',cw3,' residuo de -h/2:',ch)
cw=0.1123
out={'cw_2pt':cw2,'cw_3pt':cw3,'res_h':ch,'coef':np.pi**2/(8*c),'frac_alpha':2*cw/re,'filas':[]}
print('coef pi^2/(8c)=',np.pi**2/(8*c),' fraccion de alpha_y = 2 c_w/r_e =',2*cw/re)
B={50:1.1911617,100:1.1907468,200:1.1906458,400:1.1906208,800:1.1906145,1600:1.1906128}
A={50:1.1911616,100:1.1907465,200:1.1906452,400:1.1906197,800:1.1906124,1600:1.1906083}
bB={50:1.2e-4,100:2.6e-5,200:5.5e-6,400:3.1e-6,800:2.6e-6,1600:2.5e-6}
cr=b['cruces']
print('par  B-disparo(Tabla1)  exacto(pared R+cw)  analitico -pi2 cw/(8cR2)  cociente obs/exacto  barra B')
for R in [50,100,200,400,800,1600]:
    d0=cr[str(R)]; dw=cruce(R,2*R,cw=cw)
    obs=B[R]-d0; ex=dw-d0; an=-np.pi**2*cw/(8*c*R**2)
    print('%4d  %+.3e  %+.3e  %+.3e  %.2f  %.1e  resto(B-exacto con pared)=%+.2e'%(R,obs,ex,an,obs/ex,bB[R],B[R]-dw))
    out['filas'].append(dict(R=R,B_menos_disparo=obs,exacto_pared=ex,analitico=an,A_menos_disparo=A[R]-d0,B_menos_pared=B[R]-dw,barraB=bB[R]))
# cruce corregido definiendo y con R_ef: equivale a cruce de cajas (R+cw,2R+cw) con y propio
for R in [50,100]:
    g=lambda d: yv(d,R+cw)-yv(d,2*R+cw)
    dd=brentq(g,1.0,1.4,xtol=1e-13); print('y con R_ef: cruce',R,dd,' menos disparo nominal',dd-cr[str(R)])
    out['yRef_%d'%R]=dd-cr[str(R)]
json.dump(out,open('03_pared.json','w'),indent=1)
