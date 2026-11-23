import sympy as sp, numpy as np
s,k,z,p,w=sp.symbols('s k z p w',real=True)
# H60: numeric sweep of sm over k for p=1,z=5 and p=5,z=1
for P,Z in [(1,5),(5,1),(2,3)]:
    ks=np.linspace(min(P/Z,1)+1e-6,max(P/Z,1)-1e-6,4001); ks=ks[np.abs(ks-1)>1e-4]
    W=np.concatenate([[0],np.logspace(-4,5,4000)])
    best=max(((np.min(np.abs(1+kk*(Z-1j*W)/(1j*W-P))),kk) for kk in ks))
    print('H60',P,Z,'sweep sm,k=',best,' formula',abs(P-Z)/(P+Z),2*P/(P+Z))
r=sp.symbols('r',positive=True); print('H60 ratios', sp.solve(sp.Eq(sp.Abs(r-1)/(r+1),sp.Rational(2,3)),r))
# H66
for n in [1.2,1.5,1.8]:
    W=np.logspace(-4,4,200001); L=(1/(1j*W))**n
    print('H66 n',n,'sm num',np.min(np.abs(1+L)),'formula',np.sin(np.pi*(1-n/2)),'PM',180-np.degrees(np.angle(-1/((1j)**n))) if False else 180-90*n)
# H68: n even, find unstable root and check char eq with tau=1+1/n
for n in [2,10,50]:
    rr=sp.nsolve(1-r**n-r**(n+1),r,(sp.Rational(1,2),1),solver='bisect'); S=-n*sp.log(rr)+sp.I*sp.pi*n
    val=1-sp.exp(-S)+sp.exp(-S*(1+sp.Rational(1,n)))
    print('H68 n',n,'Re s',sp.N(sp.re(S)),'|char|',sp.N(abs(val)))
# H71 independent: K=[k1,k2], plus-sign convention u=Kx
a=sp.Rational(3,2); A=sp.Matrix([[-1,0],[1,0]]); B=sp.Matrix([a-1,1]); C=sp.Matrix([[0,1]])
k1,k2,l1,l2=sp.symbols('k1 k2 l1 l2'); K=sp.Matrix([[k1,k2]]); Lm=sp.Matrix([l1,l2])
wc,zc,wo,zo=5,sp.Rational(3,5),10,sp.Rational(3,5)
I=sp.eye(2)
solK=sp.solve(sp.Poly((s*I-A-B*K).det()-(s**2+2*zc*wc*s+wc**2),s).coeffs(),[k1,k2],dict=True)[0]
solL=sp.solve(sp.Poly((s*I-A-Lm*C).det()-(s**2+2*zo*wo*s+wo**2),s).coeffs(),[l1,l2],dict=True)[0]
print('H71 K',solK,'L',solL)
Kn=K.subs(solK); Ln=Lm.subs(solL)
Acl=sp.BlockMatrix([[A,sp.Rational(102,100)*B*Kn],[-Ln*C,A+B*Kn+Ln*C]]).as_explicit()
cp=sp.factor((s*sp.eye(4)-Acl).det()); print('H71 perturbed charpoly',sp.expand(cp*15)/15)
print('H71 eigs',[sp.N(e,10) for e in sp.Poly(cp,s).nroots()])
Acl0=Acl.subs(sp.Rational(102,100),1)
Acl0=sp.BlockMatrix([[A,B*Kn],[-Ln*C,A+B*Kn+Ln*C]]).as_explicit()
print('H71 nominal eigs',[sp.N(e,6) for e in sp.Poly((s*sp.eye(4)-Acl0).det(),s).nroots()])
Cc=sp.simplify((Kn*(s*I-A-B*Kn-Ln*C).inv()*Ln)[0]); Pl=sp.simplify((C*(s*I-A).inv()*B)[0])
print('H71 Cc(neg-fb)',sp.factor(Cc),' P',sp.factor(Pl))
Lp=sp.factor(Pl*Cc); Sx=sp.factor(1/(1+Lp)); Tx=sp.factor(Lp/(1+Lp))
print('H71 L',Lp); print('H71 S',Sx); print('H71 T',Tx)
f=sp.lambdify(s,Sx); g=sp.lambdify(s,Tx); W=np.logspace(-3,4,200001)
print('H71 Ms',np.max(np.abs(f(1j*W))),'Mt',np.max(np.abs(g(1j*W))))
