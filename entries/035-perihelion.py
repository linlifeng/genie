"""Entry 035 open time: when is perihelion, and how much does the Moon move it?
Uses pyerfa (pip install pyerfa scipy): epv00 (Earth, VSOP87-based) and moon98.
Times are TDB (UTC is about 69 s earlier). Not a research-grade ephemeris."""
import erfa, numpy as np
from scipy.optimize import minimize_scalar
def pos(jd):
    return erfa.epv00(2400000.5, jd-2400000.5)[0][0]
def emb(jd):
    return pos(jd) + erfa.moon98(2400000.5, jd-2400000.5)[0]/(1+81.3005678)
for f,name in [(lambda t: np.linalg.norm(pos(t)),'Earth'),(lambda t: np.linalg.norm(emb(t)),'EMB')]:
    a=erfa.cal2jd(2027,1,1); a=a[0]+a[1]
    best=min(np.arange(a-3,a+8,0.05), key=f)
    r=minimize_scalar(f,bracket=(best-0.1,best,best+0.1),tol=1e-12)
    y,m,d,fd=erfa.jd2cal(r.x,0); print(name, y,m,d, f"{fd*24:.4f} h TDB", f"{r.fun*149597870.7:.0f} km")
f=lambda t: -np.linalg.norm(pos(t))
a=erfa.cal2jd(2027,7,1); a=a[0]+a[1]
best=min(np.arange(a-5,a+15,0.05), key=f); r=minimize_scalar(f,bracket=(best-0.1,best,best+0.1),tol=1e-12)
y,m,d,fd=erfa.jd2cal(r.x,0); print('aphelion', y,m,d, f"{fd*24:.2f} h", f"{-r.fun*149597870.7:.0f} km")
print('sunlight ratio peri/aph', ( -r.fun/ 0.9833334586619925)**2)

# --- shifts 1990-2060 and a one-line model ---
def pos(jd): return erfa.epv00(2400000.5, jd-2400000.5)[0][0]
def emb(jd): return pos(jd) + erfa.moon98(2400000.5, jd-2400000.5)[0]/(1+81.3005678)
def tmin(f,a):
    tt=np.arange(a-4,a+12,1/96); v=[np.linalg.norm(f(x)) for x in tt]; k=int(np.argmin(v))
    # parabola refine
    y0,y1,y2=v[k-1],v[k],v[k+1]; return tt[k]+(y0-y2)/(2*(y0-2*y1+y2))/96
sh=[]
for Y in range(1990,2061):
    a=erfa.cal2jd(Y,1,1); a=a[0]+a[1]
    sh.append((tmin(pos,a)-tmin(emb,a))*24)
sh=np.array(sh)
print("Earth minus EMB perihelion time, hours, 1990-2060: min %.1f max %.1f, mean |shift| %.1f"%(sh.min(),sh.max(),abs(sh).mean()))
# prediction: max shift = (earth offset from EMB * lunar angular rate) / (a e n^2)
aE=149597870.7; e=0.0167; n=2*np.pi/365.256; off=4671; w=2*np.pi/29.53
print("predicted max |shift| hours:", off*w/(aE*e*n**2)*24)
# Model: Earth = EMB - mu*rMoon. Radial offset of Earth: dr = -mu*(rMoon . rhat).
# Perihelion of r_E = r_B + dr moves by dt = -dr'(t0)/r''(t0).
mu=1/(1+81.3005678); pr=[]
for Y in range(1990,2061):
    a=erfa.cal2jd(Y,1,1); a=a[0]+a[1]; t0=tmin(emb,a)
    def dr(t):
        B=emb(t); m=erfa.moon98(2400000.5,t-2400000.5)[0]; return -mu*np.dot(m,B/np.linalg.norm(B))
    h=0.01; d1=(dr(t0+h)-dr(t0-h))/(2*h)
    rb=lambda t: np.linalg.norm(emb(t)); d2=(rb(t0+0.5)-2*rb(t0)+rb(t0-0.5))/0.25
    pr.append(-d1/d2*24)
pr=np.array(pr)
print("model vs actual shift: correlation %.4f, worst miss %.2f h"%(np.corrcoef(pr,sh)[0,1], abs(pr-sh).max()))
