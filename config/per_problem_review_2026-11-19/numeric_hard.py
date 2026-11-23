"""Fresh motor/observer computations from visually transcribed problem matrices."""
import json
from pathlib import Path
import sympy as sp
import numpy as np
from scipy.linalg import expm
from scipy.signal import step, TransferFunction
from scipy.optimize import minimize_scalar
s=sp.symbols('s'); out={}
A=sp.Matrix([[0,0,1,0],[0,0,0,1],[-sp.Rational(9,10),sp.Rational(9,10),-sp.Rational(9,100),sp.Rational(9,100)],[sp.Rational(1,10),-sp.Rational(1,10),sp.Rational(1,100),-sp.Rational(1,100)]])
B=sp.Matrix([0,0,sp.Rational(9,10),0]); E=sp.Matrix([0,0,0,sp.Rational(1,10)]);C=sp.Matrix([[0,1,0,0]])
ks=sp.symbols('k0:4');K=sp.Matrix([ks]);target=(s+2)*(s+1)*(s*s+2*s+2)
sol=sp.solve(sp.Poly((s*sp.eye(4)-A+B*K).det()-target,s).all_coeffs(),ks)
K=K.subs(sol); Ac=A-B*K; kr=-1/(C*Ac.inv()*B)[0]
Af=np.array(Ac,float);bf=np.array(B*kr,float).ravel();ef=np.array(E,float).ravel()
def motor(t):
    x=np.linalg.solve(Af,(expm(Af*t)-np.eye(4))@bf)
    if t>=10:x+=np.linalg.solve(Af,(expm(Af*(t-10))-np.eye(4))@ef)
    return x.tolist()
out['H43']=dict(K=[str(x) for x in K],kr=str(kr),samples={str(t):motor(t) for t in (0,1,5,10,15,30)},final_y=float((-C*Ac.inv()*(B*kr+E))[0]))
Ao=sp.Matrix([[-sp.Rational(2,100),0,0],[sp.Rational(2,100),-sp.Rational(105,1000),sp.Rational(5,100)],[0,sp.Rational(1,10),-sp.Rational(55,1000)]]);Co=sp.Matrix([[0,1,0]])
ls=sp.symbols('l0:3');L=sp.Matrix(ls)
sol=sp.solve(sp.Poly((s*sp.eye(3)-Ao+L*Co).det()-(s+sp.Rational(3,100))*(s+sp.Rational(5,100))*(s+sp.Rational(1,10)),s).all_coeffs(),ls)
Ar=np.array(Ao,float);bo=np.array([1.,0,0])
def pulse(t):
    x=np.linalg.solve(Ar,(expm(Ar*t)-np.eye(3))@bo)
    if t>10:x-=np.linalg.solve(Ar,(expm(Ar*(t-10))-np.eye(3))@bo)
    return x
out['H45']=dict(L=[str(x) for x in L.subs(sol)],samples={str(t):pulse(t).tolist() for t in (10,30,100,300)},initial_observer_error=0)
out['H46']=[]
for w in (.5,1,2,5,10):
    num=np.array([100/9,10/9,100/9,0,0])*w**3
    den=np.polymul([.1,1],[1,2.5*w,2.5*w*w,w**3])
    t=np.linspace(0,100,100001);_,y=step(TransferFunction(num,den),T=t)
    out['H46'].append(dict(w=w,peak_abs=float(max(abs(y))),peak_time=float(t[np.argmax(abs(y))]),initial=float(y[0])))
Path(__file__).with_name('numeric_hard_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
