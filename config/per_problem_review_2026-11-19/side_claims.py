"""Bounded follow-up audit; no answer or verifier imports."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eig
from scipy.signal import step, TransferFunction
from scipy.optimize import brentq, minimize_scalar

out = {'H46': [], 'M67': []}
for w in (.001,.01,.02,.05,.1,.5,1,2,5,10):
    num=(1000/9)*w**3*np.array([1,.1,1,0,0])
    den=np.polymul([1,10],[1,2.5*w,2.5*w*w,w**3])
    t=np.linspace(0,100,20001)
    _,y=step(TransferFunction(num,den),T=t)
    out['H46'].append(dict(w=w,initial=float(y[0]),peak=float(max(abs(y))),time=float(t[np.argmax(abs(y))])))
nodes=np.linspace(-5,5,10);p=np.exp(2*nodes);weights=2/np.pi*(10/9)*np.exp(nodes)
def loop(w): return np.sum(weights/(1j*w+p))/(1j*w)
freq=np.geomspace(.001,100,4001)
loop_grid=np.sum(weights/(1j*freq[:,None]+p),axis=1)/(1j*freq)
for k in np.geomspace(.1,10,101):
    wc=brentq(lambda w: abs(k*loop(w))-1,.01,100)
    pm=180+np.angle(loop(wc),deg=True)
    T=k*loop_grid/(1+k*loop_grid);idx=np.argmax(abs(T))
    opt=minimize_scalar(lambda w:-abs(k*loop(w)/(1+k*loop(w))),bounds=(freq[max(0,idx-1)],freq[min(len(freq)-1,idx+1)]),method='bounded')
    A=np.zeros((11,11));A[0,1:]=k*weights;A[1:,0]=-1;A[1:,1:]=-np.diag(p)
    b=np.r_[0.,np.ones(10)];steady=-np.linalg.solve(A,b)
    poles,V=eig(A);c=np.linalg.solve(V,-steady)
    t=np.linspace(0,40/k**(2/3),4001)
    y=steady[0]+np.real(np.exp(t[:,None]*poles)@(V[0,:]*c))
    out['M67'].append(dict(k=float(k),crossover=wc,phase_margin=pm,step_peak=float(max(y)),resonance_peak=-opt.fun,max_pole_real=float(max(poles.real))))
out['M67_ranges']={key:[min(row[key] for row in out['M67']),max(row[key] for row in out['M67'])] for key in ['phase_margin','step_peak','resonance_peak','max_pole_real']}
Path(__file__).with_name('side_claims_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'H46':out['H46'],'M67_ranges':out['M67_ranges']},indent=2))

# Independent 60-digit inverse Laplace confirmation of the counterexample.
import mpmath as mp
mp.mp.dps=60
wm=mp.mpf('0.01');time=mp.mpf('65.28')
def laplace_current(s):
    return (mp.mpf(1000)/9)*wm**3*s*(s*s+s/10+1)/((s+10)*(s**3+mp.mpf('2.5')*wm*s*s+mp.mpf('2.5')*wm*wm*s+wm**3))
counter={method:str(mp.invertlaplace(laplace_current,time,method=method)) for method in ('talbot','dehoog')}
counter.update(initial=str(mp.mpf(1000)/9*wm**3),time=str(time),bandwidth=str(wm))
Path(__file__).with_name('h46_counterexample.json').write_text(json.dumps(counter,indent=2),encoding='utf-8')
