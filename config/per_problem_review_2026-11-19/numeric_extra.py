"""Independent coefficient and frequency checks for the audit."""
import json
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.optimize import minimize_scalar
from scipy.signal import residue

s=sp.symbols('s'); out={}
D=(s+1)*(s*s+10*s+40)*(s+40);N=(s+3)*(s+200)
v=sp.symbols('d2 d1 d0 c3 c2 c1 c0')
dc=s**3+v[0]*s*s+v[1]*s+v[2]
nc=v[3]*s**3+v[4]*s*s+v[5]*s+v[6]
for w in (1,10):
    F=(s*s+sp.Rational(7,5)*w*s+w*w)*sp.prod(s+j*w for j in (10,12,14,16,18))
    sol=sp.solve(sp.Poly(D*dc+N*nc-F,s).all_coeffs(),v)
    assert sp.expand((D*dc+N*nc-F).subs(sol))==0
    num=sp.Poly((N*nc).subs(sol),s)
    den=sp.Poly(F*s,s)
    rr,pp,kk=residue(np.array(num.all_coeffs(),float),np.array(den.all_coeffs(),float))
    def response(t):return float(np.real(np.sum(rr*np.exp(pp*t))))
    ts=np.linspace(0,15/w,100001);ys=np.real(np.exp(ts[:,None]*pp)@rr)
    idx=np.argmax(ys)
    opt=minimize_scalar(lambda t:-response(t),bounds=(max(0,ts[idx]-.001/w),ts[idx]+.001/w),method='bounded')
    out[f'M68_w{w}']=dict(coefficients={str(k):str(x) for k,x in sol.items()},dc_gain=str(sp.cancel(N*nc/F).subs(sol).subs(s,0)),peak=-opt.fun,peak_time=opt.x)
w=np.geomspace(.01,100,100001)
for name,x in [('submitted',np.linspace(-5,5,10)),('fresh',np.linspace(-14,14,281))]:
    dx=x[1]-x[0];p=np.exp(2*x);weights=2/np.pi*dx*np.exp(x)
    H=np.sum(weights/(1j*w[:,None]+p),axis=1)
    ratio=H*np.sqrt(1j*w)
    out['M67_'+name]=dict(magnitude_error=float(max(abs(abs(ratio)-1))),phase_error_deg=float(max(abs(np.angle(ratio,deg=True)))))
assert sp.expand(s**3*(s**3+6*s*s-6*s+34)+(s*s-s+1)*(21*s*s+7*s+1)-(s+1)**6)==0
out['H12_submitted_bezout']='exact identity confirmed'
x=sp.symbols('x',real=True)
for k in (sp.Rational(1,100),sp.Rational(1,2)):
    gap=sp.Poly(sp.expand(10000*x*(1+x)**3+(1+10000*x)*(2*k*(2-16*x+6*x*x)+k*k*(x+1)*(x+4))),x)
    if k==sp.Rational(1,100):
        assert all(c>0 for c in gap.all_coeffs())
    else:
        # Stronger bound |W*S|<=1/2; x times positive cubic.
        strong=sp.expand(gap.as_expr()-3*(1+x)**3)
        assert sp.expand(strong-x*(40000*x**3+369988*x*x-470011*x+159905)/4)==0
        assert 470011**2-4*369988*159905<0
    out[f'H23_gap_k{k}']=str(gap.as_expr())
path=Path(__file__).with_name('numeric_extra_results.json')
path.write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
