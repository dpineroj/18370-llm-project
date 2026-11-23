"""One-shot, assertion-guarded correction of the audited submission claims."""
from pathlib import Path
import sys
import json
import hashlib
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.schema import parse_entry, serialize_entry

root=Path(__file__).resolve().parents[2]
changes=[]
def edit(tier,n,transform,reason):
    p=root/'q1'/tier/f'{n:02}.md';old=p.read_text(encoding='utf-8')
    entry=parse_entry(old)
    pre,tail=entry.body.split('## Final Answer',1)
    final,rest=tail.split('## Working',1)
    revised=transform(final)
    assert revised!=final,(tier,n,'no change')
    entry.meta['solved_by'].append({'model':'OpenAI assistant (exact runtime identity unavailable)','version':None,'effort':None,'tools':['source-image mathematical audit','Python symbolic and numerical checks','submission correction']})
    entry.meta['notes']=entry.meta.get('notes','')+' 2026-11-20: '+reason+' Evidence: config/per_problem_review_2026-11-19/comparisons.md. Prior verification statements describe prior runs; fresh gate required after this edit.'
    body=pre+'## Final Answer'+revised+'## Working'+rest
    body+='\n\n2026-11-20 correction review: '+reason+' Source-image derivation and counterexample evidence are retained in config/per_problem_review_2026-11-19/. This review is not claimed to be blind; runtime identity is unavailable.\n'
    p.write_text(serialize_entry(entry.meta,body),encoding='utf-8')
    changes.append({'id':f'1.{n}.{tier}','reason':reason,'before_sha256':hashlib.sha256(old.encode()).hexdigest(),'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
def replace(a,b):
    def f(s):
        assert a in s,a
        return s.replace(a,b,1)
    return f

edit('medium',56,replace('while eliminating reference derivative kick and reducing step-response overshoot.','while eliminating reference derivative kick. For the specified numerical parameters, it also reduces step-response overshoot; this reduction is not guaranteed for arbitrary gains.'),'Restricted overshoot reduction to the demonstrated parameter choice.')
edit('medium',64,replace('has a sharp peak of $11$ ($20.83$ dB) at $\\omega = 1$ rad/s','has magnitude $11$ ($20.83$ dB) at $\\omega = 1$ rad/s and a nearby local peak approximately $11.0139$ at $\\omega = 0.99748$ rad/s'),'Distinguished resonance-frequency value from actual local loop-magnitude peak.')
edit('medium',67,replace('for **every** $k \\in [0.1, 10]$. Consequently, the closed-loop step response damping ratio, resonance peak $M_p$, and percentage overshoot remain virtually unchanged despite a 100-fold variation in plant gain.','on the sampled gain sweep. A separate 101-gain logarithmic sweep over this interval gives step overshoots approximately $29.15\\%$ to $30.86\\%$ and complementary-sensitivity peaks approximately $1.37785$ to $1.44745$. These are numerical observations of approximate invariance, not a consequence guaranteed by phase margin alone or a proof for every intermediate gain. The order-11 rational closed loop has no unique second-order damping ratio.'),'Replaced unsupported uniform damping assertion with measured finite-sweep evidence.')
edit('hard',46,lambda s:s.replace('Because the step response is dominated by this initial instantaneous jump and the subsequent transient satisfies $|I_{\\text{ff}}(t)| \\le D_{\\text{ff}}$ for all $t \\ge 0$, the peak absolute feedforward current over $0 \\le t \\le 100$ is exactly $D_{\\text{ff}} = \\frac{1000}{9} \\omega_m^3$:', 'For each of the five requested bandwidths, numerical evaluation over $0 \\le t \\le 100$ places the peak absolute current at the initial jump, with the following values:').replace('The required feedforward current scales **cubically** with the trajectory bandwidth $\\omega_m$:', 'For these five bandwidths, the computed peak current scales cubically:').replace('\\max_{t \\ge 0} |I_{\\text{ff}}(t)| \\propto \\omega_m^3.', '\\max_{0 \\le t \\le 100} |I_{\\text{ff}}(t)| = \\frac{1000}{9}\\omega_m^3, \\qquad \\omega_m\\in\\{0.5,1,2,5,10\\}.')+'\nThis cubic peak relation is restricted to the tested bandwidths. The feedthrough formula holds for every positive bandwidth, but need not be the peak: at $\\omega_m=0.01$, $I_{\\mathrm{ff}}(65.28)\\approx0.0002954175$ A exceeds $D_{\\mathrm{ff}}=0.0001111111$ A.\n\n','Removed false universal peak bound and limited scaling to requested bandwidths; retained counterexample.')
edit('hard',49,replace('When the input is chosen as $u(t) = u_0 e^{\\kappa t}$, there exists', 'For a strictly proper realization with $\\kappa\\notin\\sigma(A)$ and $C(\\kappa I-A)^{-1}B=0$, when the input is chosen as $u(t) = u_0 e^{\\kappa t}$, there exists'),'Added the nonsingularity and transfer-zero hypotheses for the optional state-space interpretation.')
edit('hard',63,replace('Without this condition, the integrand $\\frac{\\log|T(i\\omega)|}{\\omega^2}$ would possess a non-integrable $1/\\omega^2$ singularity at $\\omega = 0$, causing the integral to diverge.','If $|T(0)|\\ne1$, the nonzero constant $\\log|T(0)|$ causes a non-integrable $1/\\omega^2$ term. The normalization $T(0)=1$ also fixes the logarithm branch and derivative convention used in this proof; $T(0)=-1$ can have a finite integral but requires the corresponding logarithmic derivative $T\\prime(0)/T(0)$.'),'Corrected the necessity claim about unit DC normalization.')
edit('hard',25,replace('which is impossible for unity feedback around a plant with finite DC gain $P(0) = -1$.','which is incompatible with internal stability. Finite plant DC gain alone would not exclude a closed-loop pole at the origin.'),'Made internal stability, rather than finite plant DC gain, the reason the endpoint is excluded.')
edit('hard',31,replace("By LaSalle's Invariance Principle, every trajectory",'For a nonzero initial radius $r(0)$, radial monotonicity keeps the trajectory in the compact positively invariant annulus $\\min(r(0),v_0)\\le r\\le\\max(r(0),v_0)$, which excludes the origin. Applying LaSalle on this annulus, every trajectory'),'Specified the compact invariant annulus required by the LaSalle argument.')
edit('hard',39,replace('The system is reachable if and only if $\\det(W_r) \\neq 0$. Therefore,','For signed velocity the complete exceptional set is $v_0\\in\\{0,+a\\sqrt{g/h},-a\\sqrt{g/h}\\}$. At the negative critical velocity only the stable lean mode is unreachable, so the system remains stabilizable. The system is reachable if and only if $\\det(W_r) \\neq 0$. Restricting to forward velocities $v_0\\ge0$,'),'Included the negative critical velocity and separated reachability from stabilizability.')
edit('hard',67,lambda s:s+'\nTo derive these identities, put $Q=P_0C_0$ and $D=1+Q(1-e^{-s\\tau})$. Then\n$$\nPC=\\frac{e^{-s\\tau}Q}{D},\\qquad 1+PC=\\frac{D+e^{-s\\tau}Q}{D}=\\frac{1+Q}{D}.\n$$\nTaking the reciprocal and multiplying by $PC$ gives the stated $S$ and $T$, respectively.\n\n','Added the return-difference derivation to the submitted answer.')
edit('hard',69,replace('has rank 1 at every frequency $s = i\\omega$. Its singular values are:', 'factors as $H=u v^{T}/(1+PC)$, where $u=(1,C)^T$ and $v=(1,P)^T$. Thus it has rank one wherever the expressions are finite, and the nonzero eigenvalue of $HH^*$ is $\\|u\\|_2^2\\|v\\|_2^2/|1+PC|^2$. Taking square roots proves the following singular values; at poles or zeros use continuous limits on the Riemann sphere:'),'Added the outer-product proof of the singular-value formula.')
edit('medium',29,replace('tends to $0$ exactly when $t$ is a Lebesgue point','tends to $0$ whenever $t$ is a Lebesgue point'),'Removed an unproved necessity assertion from the approximate-identity bound.')
edit('medium',17,replace('\\right)\\to\\infty,','\\right),'),'Removed a positive-infinity limit that depended on the sign of the reference; the displayed ramp formula gives the correct sign.')
(Path(__file__).parent/'corrections_2026-11-20.json').write_text(json.dumps(changes,indent=2),encoding='utf-8')
print('Corrected',len(changes),'answer records')
