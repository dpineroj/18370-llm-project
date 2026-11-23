"""Install targeted regression checks for the demonstrated audit counterexamples."""
from pathlib import Path
root=Path(__file__).resolve().parents[2]
def insert(tier,n,code):
    p=root/'verify'/tier/f'{n:02}.py';s=p.read_text(encoding='utf-8')
    assert s.count('c.finish()')==1
    p.write_text(s.replace('c.finish()',code+'\nc.finish()'),encoding='utf-8',newline='\n')

insert('hard',46,r'''
# The feedthrough is not a universal peak bound: slower trajectories are a regression.
small_om = 0.01
small_num = (1000 / 9) * small_om**3 * np.array([1., .1, 1., 0., 0.])
small_den = np.convolve([1., 10.], [1., 2.5*small_om, 2.5*small_om**2, small_om**3])
_, small_y = signal.step(signal.TransferFunction(small_num, small_den), T=np.linspace(0., 100., 20001))
c.check("small bandwidth disproves universal feedthrough peak bound", max(abs(small_y)) > 2.6*small_y[0])
from _lib.answer import final_answer_text
submitted = final_answer_text("hard", 46)
c.check("submitted scaling is restricted to tested bandwidths", "restricted to the tested bandwidths" in submitted and "for all $t \\ge 0$" not in submitted)
for method_name, result in [("RK45", sol_rk), ("Radau", sol_rad)]:
    c.check("ODE completed " + method_name, result.success and np.isclose(result.t[-1], 20.))
''')
insert('medium',56,r'''
# Independent all-unit-gains counterexample: architecture (b) has twice the overshoot.
reg_t = np.linspace(0., 20., 20001)
_, reg_a = signal.step(signal.TransferFunction([1., 1., 1.], [2., 2., 1.]), T=reg_t)
_, reg_b = signal.step(signal.TransferFunction([1.], [2., 2., 1.]), T=reg_t)
c.check("overshoot reduction is not universal", max(reg_b) > max(reg_a) and np.isclose(max(reg_b)-1, 2*(max(reg_a)-1), atol=1e-9))
from _lib.answer import final_answer_text
c.check("submitted overshoot claim is qualified", "not guaranteed for arbitrary gains" in final_answer_text("medium", 56))
for name, result in list(globals().copy().items()):
    if name.startswith("sol_") and hasattr(result, "success"):
        c.check("ODE completed " + name, result.success and np.isclose(result.t[-1], 10.))
''')
p=root/'verify/medium/64.py';s=p.read_text(encoding='utf-8');s=s.replace('local peak at w = 1','neighboring samples are below resonance-frequency value');p.write_text(s,encoding='utf-8',newline='\n')
insert('medium',64,r'''
from scipy.optimize import minimize_scalar
peak_result = minimize_scalar(lambda w: -abs(L_res(w)), bounds=(.98, 1.01), method="bounded")
c.check("actual local loop peak is below unit frequency", abs(peak_result.x-.99747587) < 1e-5 and abs(peak_result.fun+11.01389115) < 1e-5)
c.check("reject resonance value as exact local maximum", abs(L_res(.9975)) > abs(L_res(1.)))
from _lib.answer import final_answer_text
c.check("submitted local peak location", "0.99748" in final_answer_text("medium", 64))
''')
insert('hard',39,r'''
c.check("negative critical speed also unreachable", sp.simplify(det_Wr.subs(v0, -v0_crit)) == 0)
c.check("negative critical speed hides stable pole", sp.simplify(zero_P.subs(v0, -v0_crit) + sp.sqrt(g/h)) == 0)
''')
insert('hard',67,r'''
from _lib.answer import final_answer_text
c.check("submitted proof includes return-difference step", "D+e^{-s\\tau}Q" in final_answer_text("hard", 67))
''')
insert('hard',69,r'''
from _lib.answer import final_answer_text
c.check("submitted singular-value derivation included", "nonzero eigenvalue of $HH^*$" in final_answer_text("hard", 69))
''')
for p in (root/'q1').rglob('*.md'):
    if p.read_bytes().count(b'2026-11-20 correction review:'):
        p.write_text(p.read_text(encoding='utf-8'),encoding='utf-8',newline='\n')
print('Installed six verifier regressions; normalized edited answer line endings.')
