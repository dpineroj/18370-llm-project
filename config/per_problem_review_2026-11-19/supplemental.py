"""Audit-only supplemental computations. No imports from project verifiers."""
from pathlib import Path
import json
import numpy as np
import sympy as sp
from scipy.optimize import brentq, minimize_scalar
from scipy.signal import lsim, TransferFunction
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base = Path(__file__).parent
out = {}
s, x = sp.symbols('s x', real=True)
dc = s*(s*s+4)*(s*s+sp.Rational(79,5)*s+sp.Rational(2596,25))
nc = (43429*s**5+73020*s**4+205716*s**3+172080*s*s+128000*s+32000)/125
assert sp.expand(s*(s*s+s/5+1)*dc+nc-(s+2)**8) == 0
out['M11_identity'] = 'exact zero residual'
gap = sp.Poly(sp.expand(sp.Rational(22,45)**2*(10000*x+1)*(x+9)**3-sp.Rational(1,25)*(x+4)*(x+1)*(x+1089)),x)
assert all(c >= 0 for c in gap.all_coeffs())
out['H24_exact_norm_certificate'] = str(gap.as_expr())
def delay_margin(k):
    r = minimize_scalar(lambda t: 1-2*k*np.sin(t)/t+k*k/t**2,bounds=(.01,2),method='bounded')
    return np.sqrt(r.fun), r.x
out['H55'] = dict(margin=delay_margin(.5)[0], theta=delay_margin(.5)[1], kmax=brentq(lambda k:delay_margin(k)[0]-.6,.5,.6))
A=np.array([[.25,.25],[-.375,.125]])
out['M31_delta_per_unit_G'] = [dict(k=k, C=float((np.eye(2)-np.linalg.matrix_power(A,k))[0,0]/30),I=float((np.eye(2)-np.linalg.matrix_power(A,k))[1,0]/30)) for k in range(9)]
w=np.geomspace(.001,1000,10001)
fig,ax=plt.subplots(2,3,figsize=(14,8))
for sig in (.1,1,10):
    z=sig+1j*w; ax[0,0].loglog(w,abs(1/(z**3+2*z*z+2*z+1)),label=str(sig))
ax[0,0].set_title('M13: vertical-line magnitude');ax[0,0].legend()
k=np.linspace(0,12,2001);roots=np.array([np.roots([1,3-v,v]) for v in k]);ax[0,1].plot(roots.real,roots.imag,'.',ms=1);ax[0,1].set_title('M26: eigenvalue locus');ax[0,1].set_aspect('equal')
t=np.linspace(0,100,20001)
for name,num,den in [('resonant',[1,.1,1],[1,1.1,2.1,1]),('PI',[1,0],[1,1,1])]:
    _,y,_=lsim(TransferFunction(num,den),np.sin(t),t)
    ax[0,2].plot(t,y,label=name)
    out['M64_'+name]=dict(last_cycle_peak=float(max(abs(y[t>90]))))
ax[0,2].set_title('M64: sinusoidal disturbance');ax[0,2].legend()
z=1j*w;L=(1+z/(z*z+.1*z+1))/z
opt=minimize_scalar(lambda v:-abs((1+1j*v/((1j*v)**2+.1j*v+1))/(1j*v)),bounds=(.95,1.05),method='bounded')
out['M64_local_peak']=dict(w=opt.x,magnitude=-opt.fun)
S=(z*z-z-2)*(z-33)/(z+3)**3;W=.2/(100*z+1);CS=(43*z+39)*(z*z-z-2)/(z+3)**3
for label,v in [('S',S),('W',W),('CS',CS),('WS',W*S)]:ax[1,0].semilogx(w,20*np.log10(abs(v)),label=label)
ax[1,0].set_title('H24: Bode magnitudes');ax[1,0].legend()
for n in (1.2,1.5,1.8):
    v=(1/(1j*w))**n;ax[1,1].semilogx(w,20*np.log10(abs(v)),label=str(n)); ax[1,2].plot(v.real,v.imag,label=str(n))
ax[1,1].set_title('H66: Bode magnitude (phase = -90n deg)');ax[1,1].legend()
ax[1,2].set(xlim=(-3,.2),ylim=(-3,.2),title='H66: positive-frequency Nyquist');ax[1,2].plot(-1,0,'rx');ax[1,2].legend()
for a in ax.flat:a.grid(True)
fig.tight_layout();fig.savefig(base/'supplemental_plots.png',dpi=140);plt.close(fig)
# H57: solve exactly through the saturated central segment from (0,b).
# For b>=2.5 it reaches e=-1 while saturated, with x2=b-1/2.
# For 1<b<2.5 saturation ends at e=1-sqrt(2*b-1), then linear flow.
# Basin threshold is where that subsequent linear trajectory first touches e=-1.
from scipy.linalg import expm
Ac=np.array([[-1.,-1.],[1.,0.]])
def min_error(b):
    e=1-np.sqrt(2*b-1);v=np.array([e,1-e])
    r=minimize_scalar(lambda t:(expm(Ac*t)@v)[0],bounds=(0,5),method='bounded')
    return r.fun
e=1-np.sqrt(3);v=np.array([e,1-e])
cross=brentq(lambda t:(expm(Ac*t)@v)[0]+1,0,.5)
integrator=float((expm(Ac*cross)@v)[1])
out['H57_from_0_2'] = dict(terminal_error=-integrator,terminal_integrator=integrator)
out['H57_basin_boundary'] = brentq(lambda b:min_error(b)+1,1,2.4)
(base/'supplemental_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
