"""Entry 035 open time: length of the apparent solar day through 2026 (pyerfa; sidereal day 86,164.0905 s)."""
import erfa, numpy as np
# apparent solar day length = 86400 s * (1 + d(alpha_sun - RA_mean)/d(2pi)) approx via sidereal:
# a solar day is the time for Earth to rotate 360deg + the Sun's RA advance that day.
def ra_sun(jd):
    pvh,_=erfa.epv00(2400000.5,jd-2400000.5); s=-pvh[0]   # geocentric Sun, ICRS (equatorial J2000)
    rnpb=erfa.pnm06a(2400000.5,jd-2400000.5); v=rnpb@s     # to true equator of date
    return np.arctan2(v[1],v[0])
a=erfa.cal2jd(2026,1,1); a=a[0]+a[1]
sid=86164.0905  # sidereal day, s (remembered)
out=[]
for k in range(365):
    t=a+k; d=(ra_sun(t+1)-ra_sun(t))%(2*np.pi)
    # solar day: rotate 2pi + d at sidereal rate
    out.append((k, sid*(1+d/(2*np.pi))/ (1) ))
L=np.array([o[1] for o in out]); k=L.argmax(); j=L.argmin()
dm=lambda k: erfa.jd2cal(a+k,0)[1:3]
print("longest solar day 2026:", dm(k), f"{L[k]-86400:+.1f} s", " shortest:", dm(j), f"{L[j]-86400:+.1f} s", " mean", f"{L.mean()-86400:+.2f} s")
print("around perihelion (Jan 3, 2027):", [f"{x-86400:+.1f}" for x in L[-12:]])
