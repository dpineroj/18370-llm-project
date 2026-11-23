import numpy as np, sympy as sp
from scipy.optimize import brentq
# H68 submitted examples: x + x^tau = 1, sigma=-ln x; also verify char eq at s=sigma+2*pi*m*i
for tau,m in [(1.1,5),(0.9,5),(1.01,50)]:
    x=brentq(lambda x:x+x**tau-1,1e-12,1); sig=-np.log(x); s=sig+2j*np.pi*m
    print('H68 tau',tau,'sigma',round(sig,4),'|char|',abs(1-np.exp(-s)+np.exp(-tau*s)))
# H71 peak frequency and critical gain factor
s=sp.symbols('s'); Sx=s*(s+1)*(3*s**2+51*s+6220)/(3*(s**2+6*s+25)*(s**2+12*s+100))
f=sp.lambdify(s,Sx); W=np.logspace(-2,3,2000001); M=np.abs(f(1j*W)); print('H71 Ms',M.max(),'at w',W[M.argmax()])
A=np.array([[-1,0],[1,0.]]); B=np.array([[0.5],[1.]]); C=np.array([[0,1.]]); K=np.array([[70/3,-50/3]]); L=np.array([[-89.],[-11.]])
def maxre(g): return np.max(np.linalg.eigvals(np.block([[A,g*B@K],[-L@C,A+B@K+L@C]])).real)
g=brentq(maxre,1.0,1.2); print('H71 critical gain factor',g, 'check below/above',maxre(g-1e-4),maxre(g+1e-4))
# gain margin lower side too
try: print('H71 lower critical',brentq(maxre,0.01,1.0))
except Exception as e: print('H71 no lower crossing in (0.01,1):',maxre(0.01),maxre(0.5))
