"""Fresh audit computations; does not import repository verifiers or answers."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
from scipy.signal import step, TransferFunction

out = {}
x = brentq(lambda x: x/2+np.arctan(x)-np.pi, np.pi, 2*np.pi)
out['M51'] = dict(wpc=x, critical_gain=(1+x*x)/2)
def loop(w):
    s = 1j*w
    return (.5*s+1)*(6.484*s+4)/(s*s*(s*s+4.242*s+5.756792))
w = brentq(lambda w: abs(loop(w))-1, .1, 10)
opt = minimize_scalar(lambda w: abs(1+loop(w)), bounds=(.2,20), method='bounded')
out['M53'] = dict(wgc=w, phase_margin=180+np.angle(loop(w),deg=True), sm=opt.fun, wsm=opt.x)
t = np.linspace(0,20,20001)
for label,num,den in [('M56a',[.2,3,5],[1.2,4,5]),('M56b',[5],[1.2,4,5])]:
    _,y=step(TransferFunction(num,den),T=t)
    out[label]=dict(peak=float(y.max()),peak_time=float(t[y.argmax()]),initial=float(y[0]))
for r in (1,2,3):
    for aw in (False,True):
        def rhs(t,x):
            e=r-x[0]; u=np.clip(e+x[1],-1,1)
            return [u,u-x[1] if aw else e]
        sols=[solve_ivp(rhs,(0,20),[0,0],method=m,t_eval=t,rtol=1e-10,atol=1e-12,max_step=.02) for m in ('RK45','Radau')]
        for sol in sols:
            assert sol.success, sol.message
            assert sol.t[-1]==20
        delta=float(np.max(np.abs(sols[0].y-sols[1].y)))
        assert delta<2e-6,delta
        y,xi=sols[1].y; v=r-y+xi;u=np.clip(v,-1,1)
        bad=np.flatnonzero(abs(y-r)>.02*r)
        out[f'M58_R{r}_AW{aw}']=dict(peak=float(y.max()),xi_peak=float(xi.max()),v_peak=float(v.max()),u_min=float(u.min()),settling=float(t[bad[-1]+1]),y20=float(y[-1]),solver_difference=delta)
out['M38']=[]
beta=np.sqrt(15)/4
for a in (-2,-1,-.5,0,.5,1,2):
    f=lambda t: 1+np.exp(-t/4)*(-np.cos(beta*t)+(a-.25)/beta*np.sin(beta*t))
    grid=np.linspace(0,30,30001);y=f(grid)
    ts=[]
    for level in (.1,.9):
        k=np.flatnonzero((y[:-1]<level)&(y[1:]>=level))[0]
        ts.append(brentq(lambda t:f(t)-level,grid[k],grid[k+1]))
    out['M38'].append(dict(a=a,t10=ts[0],t90=ts[1],peak=float(y.max())))
path=Path(__file__).with_name('numeric_medium_results.json')
path.write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
