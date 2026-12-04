import numpy as np, json, time
from radial_b import *
out={}
t=time.time()
dc=dc_cero(); out['dc_energia_cero']=dc
print('dc =',repr(dc), ' (articulo 1.1906124210606)')
# c y r_e
def inva(d,E=0.0,rm=60.0):
    u,up=ulog(d,E,rm); return up/(up*rm-u)   # u ~ (r-a) => 1/a
h=1e-4
c=-(inva(dc+h)-inva(dc-h))/(2*h); out['c']=c
# r_e: k cot eta = -1/a + r_e k^2/2 ; u~sin(kr+eta): cot(k rm+eta)=up/(k u)
def kcot(d,E,rm=60.0):
    u,up=ulog(d,E,rm); k=np.sqrt(2*E); ct=up/(k*u)   # cot(k rm + eta)
    t_=np.tan(k*rm); # cot(eta)= (ct*... ) : cot(A-B)=(cotA cotB+1)/(cotB-cotA)
    cotB=1/t_
    return k*(ct*cotB+1)/(cotB-ct)
sl=lambda E1,E2:(kcot(dc,E2)-kcot(dc,E1))/(E2-E1)
re=2*sl(1e-5,2e-5)-sl(2e-5,4e-5); out['r_e']=re
print('c =',c,' r_e =',re)
alpha=np.pi**2*re/(16*c); beta=3*np.pi**2*re**2/(32*c)
out['alpha_y']=alpha; out['beta_y']=beta; out['coef_pared_pi2_8c']=np.pi**2/(8*c)
print('alpha_y',alpha,'beta_y',beta,'pi^2/(8c)=',np.pi**2/(8*c))
# E0 libre en 1.19 (R enorme) y en cajas
for R in [1600,3200,12800,25600,1e6]:
    e=E0box(1.19,R); out['E0_1.19_R%d'%R]=e; print('E0(1.19,R=%g)='%R,e)
out['a_s_1.19']=1/inva(1.19); print('a_s(1.19)=',out['a_s_1.19'])
# Tabla 1 disparo
tab={'50/100':1.191237550,'100/200':1.190764616,'200/400':1.190649967,'400/800':1.190621745,'800/1600':1.190614744,'1600/3200':1.190613001}
cr={}
for R in [5,10,12.5,25,50,100,200,400,800,1600,3200]:
    d=cruce(R,2*R); cr[R]=d
    k='%d/%d'%(R,2*R)
    print('cruce %-10s %.10f  d*-dc=%+.4e  art=%s  ley(a/R2+b/R3)=%.4e'%(k,d,d-dc,tab.get(k,''),alpha/R**2+beta/R**3))
out['cruces']={str(k):v for k,v in cr.items()}
out['cruces_menos_dc']={str(k):v-dc for k,v in cr.items()}
print('t',time.time()-t)
json.dump(out,open('01_base.json','w'),indent=1)
