"""M3: protocolo ciego con el solucionador RADIAL propio (no integral de camino).
REGLA DECLARADA ANTES DE CALCULAR (no usa dc, c, r_e ni ninguna constante del umbral):
 1. Cajas (R,2R,4R). Cruces d1=cruce(R,2R), d2=cruce(2R,4R) de y=2R^2E0/pi^2, buscados en el corchete ciego [1.0,1.4].
 2. Estimador: dhat = d2-(d1-d2)/3 (Richardson, exponente teorico 2).
 3. Barra: b = |dhat(p=2)-dhat(p=3)| = (d1-d2)(1/3-1/7)  (sensibilidad a +1 en el exponente) + error numerico del cruce (1e-9).
    Para emular la integral de camino se usan ademas las barras publicadas (A: 2.3e-4, B: 7.4e-5 para 50/100/200).
 4. Veredicto para un delta de prueba: LIGADO si delta<dhat-b; NO LIGADO si delta>dhat+b; INDECISO si no.
 5. Criterio de signo con la misma caja mayor: LIGADO si E0(delta,4R)<0; si no, INDECISO (E>0 en caja no prueba nada).
La verdad (dc de energia cero) solo se usa para etiquetar los casos, despues de fijar dhat y b."""
import numpy as np, json
from radial_b import *
from scipy.stats import norm
Ds=[1e-2,3e-3,1e-3,3e-4,1e-4,3e-5]
out={'Deltas':Ds,'conjuntos':{}}
est={}
for R in [25,50,100]:
    d1=cruce(R,2*R); d2=cruce(2*R,4*R)
    dh=d2-(d1-d2)/3; b=(d1-d2)*(1/3-1/7)+1e-9
    est['radial %d/%d/%d'%(R,2*R,4*R)]=(dh,b,4*R)
# emulacion de la integral de camino: pared en R+c_w, y con R nominal; barras publicadas
cw=0.1123
d1=cruce(50,100,cw=cw); d2=cruce(100,200,cw=cw); dh=d2-(d1-d2)/3
est['radial+pared c_w, barra A (2.3e-4) 50/100/200']=(dh,2.3e-4,200)
est['radial+pared c_w, barra B (7.4e-5) 50/100/200']=(dh,7.4e-5,200)
# cruces publicados de la integral de camino (Tabla 1), misma regla
est['camino publicado A 50/100/200']=((4*1.1907465-1.1911616)/3,(4*8.4e-5+3.5e-4)/3,200)
est['camino publicado B 50/100/200']=((4*1.1907468-1.1911617)/3,(4*2.6e-5+1.2e-4)/3,200)
# ---- aqui se revela la verdad
dc=dc_cero()
def fila(nombre,dh,b,Rmax):
    print('\n%s: dhat=%.8f  b=%.2e   (dhat-dc=%+.2e, |sesgo|/b=%.2f, dc dentro de la barra: %s)'%(nombre,dh,b,dh-dc,abs(dh-dc)/b,abs(dh-dc)<b))
    M={'lig':{'LIGADO':0,'NO LIGADO':0,'INDECISO':0},'nolig':{'LIGADO':0,'NO LIGADO':0,'INDECISO':0}}
    S={'LIGADO':0,'INDECISO':0}; det=[]
    for s,lab in [(-1,'lig'),(+1,'nolig')]:
        for D in Ds:
            d=dc+s*D
            v='LIGADO' if d<dh-b else ('NO LIGADO' if d>dh+b else 'INDECISO')
            M[lab][v]+=1
            sg=''
            if Rmax is not None:
                e=E0box(d,Rmax); sg='LIGADO' if e<0 else 'INDECISO'
                if s<0: S[sg]+=1
            det.append((s*D,v,sg))
            print('   delta-dc=%+.0e  cruce: %-9s  signo(R=%s): %s'%(s*D,v,Rmax,sg))
    print('   MATRIZ cruce  verdad ligado  ->',M['lig'],'\n                 verdad no lig. ->',M['nolig'])
    print('   signo (R=%s): ligados detectados %d de 6; del lado no ligado nunca decide'%(Rmax,S['LIGADO']))
    return dict(dhat=dh,barra=b,sesgo=dh-dc,matriz=M,signo_ligados_detectados=S['LIGADO'],detalle=det)
for k,(dh,b,Rm) in est.items():
    out['conjuntos'][k]=fila(k,dh,b,Rm)
# Sensibilidad: si las barras por par de la integral de camino fueran 1 sigma gaussianas independientes
print('\nSi las barras por par se leen como 1 sigma gaussiana independiente (el articulo no declara cobertura):')
for nom,s1,s2 in [('A',3.5e-4,8.4e-5),('B',1.2e-4,2.6e-5)]:
    sig=np.sqrt(16*s2**2+s1**2)/3; b=(4*s2+s1)/3; bias=-5.3e-6
    pc=norm.cdf((b-bias)/sig)-norm.cdf((-b-bias)/sig)
    print('  %s: sigma(dhat)=%.2e, barra lineal=%.2e=%.2f sigma, cobertura de dc=%.3f'%(nom,sig,b,b/sig,pc))
    r=[]
    for D in Ds:
        # caso ligado delta=dc-D: error si dhat+b<delta ; acierto si delta<dhat-b
        pe=norm.cdf((-D-b-bias)/sig); pa=1-norm.cdf((-D+b-bias)/sig)
        # caso no ligado delta=dc+D: error si delta<dhat-b ; acierto si delta>dhat+b
        pe2=1-norm.cdf((D+b-bias)/sig); pa2=norm.cdf((D-b-bias)/sig)
        r.append((D,pa,pe,pa2,pe2)); print('    D=%.0e  ligado: acierta %.3f yerra %.4f | no ligado: acierta %.3f yerra %.4f'%(D,pa,pe,pa2,pe2))
    out['gauss_'+nom]=dict(sigma=sig,barra=b,cobertura=pc,filas=r)
json.dump(out,open('04_ciego.json','w'),indent=1)
