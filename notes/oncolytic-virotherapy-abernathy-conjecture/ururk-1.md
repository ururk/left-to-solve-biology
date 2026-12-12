# A unique spectral crossing for the Abernathy–Abernathy–Stevens model

This is a partial result for [the cancer evolution challenge](https://lefttosolve.com/biology/p/oncolytic-virotherapy-abernathy-conjecture). It proves the spectral classification of the positive equilibrium. The nonlinear convergence and periodic-orbit questions remain open.

## Statement

Use the definitions from [PR 10](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/10). The Lean theorem `spectral_classification` proves existence of a threshold and the following results for every real $0<N<\delta_V$.

* There is exactly one positive equilibrium.
* For $N>N_0$, every complex root of the Jacobian characteristic polynomial has strictly negative real part.
* For $N=N_0$, the only roots in the closed right half-plane are a simple pair $\pm iy$ with $y>0$.
* For $N<N_0$, the only roots there are a simple pair $x\pm iy$ with $x,y>0$.

Here `RightPair` specifies a biconditional for all complex numbers with nonnegative real part and requires the derivative of the polynomial to be nonzero at each such root. No multiplicity assumption is needed.

The threshold satisfies the exact enclosure
$$
\frac{819194611143281390411}{10^{24}} < N_0 <
\frac{819194611143281390412}{10^{24}} .
$$
For the third Hurwitz determinant $H=a_3a_2a_1-a_1^2-a_3^2a_0$ at the equilibrium, `rh_zero_unique`, `rh_pos_full` and `rh_neg_full` give uniqueness of the zero and both strict signs over the entire branch. For $0<N\le 1/500$ and $N\ne N_0$, `rh_linear` strengthens this to
$$
|H|>150000\,|N-N_0|.
$$
The bound is for the determinant. It does not estimate the derivative of an individual eigenvalue.

## Argument

1. Use @Sy-Zhang's parametrization $t=I/V$, with $N=N(t)$ and $0<t<t_{\max}<2/25$. The function $N(t)$ is strictly decreasing and has endpoint values $\delta_V,0$. The intermediate value theorem gives existence for every interior parameter. Injectivity gives uniqueness.
2. Multiplying $H$ by a positive constant times $D(t)^4$, with $D$ the quadratic denominator of $V(t)$, gives the degree-eight polynomial $G$ in `hopfG`. The identity `hopfG_eq` is checked by ring normalization starting from the Jacobian. SymPy helped find the integer coefficients. All identities and inequalities are proved in Lean.
3. For $0<s<t\le t_{\max}$, factor $G(s)t^4-G(t)s^4$ by $t-s$. The contributions from degrees zero through three are positive, degree four cancels, and after extracting $s^4t^4$ from the remaining terms, the negative quadratic and cubic terms can be bounded at $s=t=2/25$. The explicit positive remainder in `hopfG_gap` proves strict decrease of $G(t)/t^4$. This avoids any assumption about roots outside the admissible interval. Two rational evaluations isolate the crossing. For $N\le1/500$ one has $t\ge1/20$, $600\le D(t)\le14000t$ and $3(N(s)-N(t))<t-s$ when $1/20\le s<t\le t_{\max}$. Combining these inequalities gives the linear margin.
4. All four nonleading characteristic coefficients are positive. The key cancellation follows from the equilibrium equations. With $q=\gamma E+\delta_I$, one has $(q\delta_V-U\alpha\delta_I)V=qN>0$. The remaining expressions are sums of positive terms.
5. Write the shifted polynomial as $p(X+x)=X^4+AX^3+BX^2+FX+D$. For $x\ge0$ all four coefficients are positive. Then $x+iy$ is a root precisely when $H(x)=ABF-F^2-A^2D=0$ and $y^2=F/A$. Such roots are simple because $\Re p'(x+iy)=-2F$. Whenever $H(x)\ge0$ we have $B^2\ge4D$ by completing a square. Expanding the determinant after another positive shift gives a strictly positive value. Thus there is at most one nonnegative real part of a root. When $H(0)<0$ a positive zero exists by continuity, using an explicit upper endpoint with positive determinant. This yields the full classification.

## Provenance and scope

Developed by @ururk with OpenAI Codex (gpt-6). This extends my board proof #3387 of subgoal 2 in @dhillonv10's plan #1677. It uses the proposed definitions by @brightburrow, the rational parametrization, characteristic-polynomial expansion and threshold existence proof by @Sy-Zhang ([PR 219](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/219), desk #738). Desk notes #434 and #1599 provided context on the crossing. No numerical sign test or simulated trajectory enters the proof. The global convergence work in [PR 212](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/212) is separate.

## Replay

Use the [biology repository](https://github.com/lefttosolve-bio/left-to-solve-biology/tree/a84d25c5621c4f1c416613194da4408ccc15bc2b) with the pinned Lean and Mathlib 4.33.1 dependencies cached. From the checkout root, save the exact [pinned dependency](https://github.com/Sy-Zhang/open-math-agents/blob/5ffa0e334aa8fc256cb03685f144e21afec5c841/biology-drafts/oncolytic-virotherapy-abernathy-conjecture/PartialResults.lean) as `HopfBase.lean` and the single Lean block below as `Classification.lean`. The expected SHA-256 hashes are

```text
caaaf046348376fcf820e3384d1c2195c678f8f2f3a11c8019f5cfa9f38d480d  HopfBase.lean
33b6d5707bf3e12b651299f5f7d77881c6425e1b6dec10f038e933a5fd1a94a2  Classification.lean
```

```sh
export LEAN_PATH="$PWD:$(lake env printenv LEAN_PATH)"
lean -DautoImplicit=false -DrelaxedAutoImplicit=false -o HopfBase.olean HopfBase.lean
lean -DautoImplicit=false -DrelaxedAutoImplicit=false -o Classification.olean Classification.lean
cat > Audit.lean <<'EOF'
import Classification
#print axioms Bio.oncolytic_virotherapy_abernathy_conjecture.spectral_classification
#print axioms Bio.oncolytic_virotherapy_abernathy_conjecture.rh_linear
#print axioms Bio.oncolytic_virotherapy_abernathy_conjecture.rh_zero_unique
EOF
lean Audit.lean
```

Each axiom report should contain only `propext`, `Classical.choice` and `Quot.sound`. This note is for mathematical review. It does not supply the global theorem required by the problem's proof checker.

## Lean source

```lean
import HopfBase

/-!
Exact sign of the third Hurwitz determinant on the positive equilibrium branch.
Uses @Sy-Zhang's PartialResults.lean (5ffa0e334aa8fc256cb03685f144e21afec5c841)
and the problem definitions from @brightburrow's PR 10. Board 2 of plan 1677.
-/

namespace Bio.oncolytic_virotherapy_abernathy_conjecture

set_option autoImplicit false

noncomputable def hopfG (t : ℝ) : ℝ :=
  173996402395760869851148603851299994457091689097330256000000000
    + 9901351668864176179264405033123178798321120824860924965014073640000 * t ^ 1
    + 209773601376796219246042816740058213193970109276895642235872235213505948 * t ^ 2
    + 1961991489532237619262596230647239065312653371861279859730188065893662535741 * t ^ 3
    + 6828816828078020713159683227611255594928399335753092149090959897364885507352209 * t ^ 4
    - 117143003146133754628690043810271513066181242944220114664979398396966166644829778 * t ^ 5
    - 1890472727984463125552832237899523108253661725267457569158794330525723611872959 * t ^ 6
    + 3196010239929691972123270208257324955151583499143018700858279890706644371867989235 * t ^ 7
    + 2007035452575743136597152863766833807776391081749179705048222143541527093450350000 * t ^ 8

set_option maxHeartbeats 4000000 in
private lemma rh4_scale (d a b c e f g h i j k l m : ℝ) :
    RH4 a b c e f g h i j k l m * d ^ 6 =
    RH4 (a*d) (b*d) (c*d) (e*d) (f*d) (g*d) (h*d) (i*d) (j*d) (k*d) (l*d) (m*d) := by
  unfold RH4
  ring

set_option maxHeartbeats 8000000 in
theorem hopfG_eq {t : ℝ} (ht : 0 ≤ t) :
    routhHurwitz (Peq t) * (Dt t ^ 4 * 16248823741268633328100000000000000000000000000000000000000) = hopfG t := by
  have h := Vt_mul_Dt ht
  have hU : 1 - t * Vt t - 2 * (t * (kk * t * Vt t + 322581 / 100000)) -
      Vt t - kk * t * Vt t = -(t * (kk * t * Vt t + 322581 / 100000)) := by
    unfold Dt at h
    linear_combination -h
  apply mul_right_cancel₀ (pow_ne_zero 2 (Dt_pos ht).ne')
  rw [routhHurwitz_Peq, show ∀ r : ℝ, r * (Dt t ^ 4 * 16248823741268633328100000000000000000000000000000000000000) * Dt t ^ 2 =
      r * Dt t ^ 6 * 16248823741268633328100000000000000000000000000000000000000 from fun _ => by ring]
  unfold Fpoly
  rw [hU, rh4_scale]
  have hA : -(t * (kk * t * Vt t + 322581 / 100000)) * Dt t =
      -(t * (kk * t * (1 - 322581 / 100000 * t) + 322581 / 100000 * Dt t)) := by
    rw [← h]; ring
  have hB : (-1 * (kk * t * Vt t) - 322581 / 100000) * Dt t =
      -1 * (kk * t * (1 - 322581 / 100000 * t)) - 322581 / 100000 * Dt t := by
    rw [← h]; ring
  have hC : -1 * (t * Vt t) * Dt t = -1 * (t * (1 - 322581 / 100000 * t)) := by
    rw [← h]; ring
  have hD : t * (kk * t * Vt t + 322581 / 100000) * Dt t =
      t * (kk * t * (1 - 322581 / 100000 * t) + 322581 / 100000 * Dt t) := by
    rw [← h]; ring
  rw [hA, hB, hC, hD, h]
  unfold RH4 hopfG Dt kk
  ring


-- Strict decrease after dividing by the fourth power, without division.
set_option maxHeartbeats 1500000 in
theorem hopfG_gap {s t : ℝ} (hs : 0 < s) (hst : s < t) (ht : t ≤ tmax) :
    (t-s) * (s^4 * t^4 * 31210740642228790896614480000000000000000000000000000000000000000000000000000000) < hopfG s * t ^ 4 - hopfG t * s ^ 4 := by
  have ht0 := hs.trans hst
  have ht8 : t ≤ 2 / 25 := ht.trans (by unfold tmax; norm_num)
  have hs8 := hst.le.trans ht8
  have margin : 31210740642228790896614480000000000000000000000000000000000000000000000000000000 < (117143003146133754628690043810271513066181242944220114664979398396966166644829778
      + 1890472727984463125552832237899523108253661725267457569158794330525723611872959 * (s+t)
      - (3196010239929691972123270208257324955151583499143018700858279890706644371867989235 * (s^2 + s*t + t^2)
      + 2007035452575743136597152863766833807776391081749179705048222143541527093450350000 * ((s+t) * (s^2+t^2)))) := by
    apply lt_sub_iff_add_lt.mpr
    calc
      _ ≤ 31210740642228790896614480000000000000000000000000000000000000000000000000000000 + (3196010239929691972123270208257324955151583499143018700858279890706644371867989235 * ((2/25 : ℝ)^2 + 2/25*(2/25) + (2/25)^2)
          + 2007035452575743136597152863766833807776391081749179705048222143541527093450350000 * ((2/25 + 2/25) * ((2/25)^2+(2/25)^2))) := by gcongr
      _ < 117143003146133754628690043810271513066181242944220114664979398396966166644829778 := by norm_num
      _ ≤ _ := le_add_of_nonneg_right (by positivity)
  have fac : hopfG s * t ^ 4 - hopfG t * s ^ 4 = (t-s) * (
      173996402395760869851148603851299994457091689097330256000000000 * (s+t) * (s^2+t^2)
      + 9901351668864176179264405033123178798321120824860924965014073640000 * s * t * (s^2+s*t+t^2)
      + 209773601376796219246042816740058213193970109276895642235872235213505948 * s^2 * t^2 * (s+t)
      + 1961991489532237619262596230647239065312653371861279859730188065893662535741 * s^3 * t^3
      + s^4 * t^4 * (117143003146133754628690043810271513066181242944220114664979398396966166644829778
      + 1890472727984463125552832237899523108253661725267457569158794330525723611872959 * (s+t)
      - (3196010239929691972123270208257324955151583499143018700858279890706644371867989235 * (s^2 + s*t + t^2)
      + 2007035452575743136597152863766833807776391081749179705048222143541527093450350000 * ((s+t) * (s^2+t^2))))) := by
    unfold hopfG
    ring
  rw [fac]
  apply mul_lt_mul_of_pos_left _ (sub_pos.mpr hst)
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_left margin (by positivity))
    (le_add_of_nonneg_left (by positivity))

theorem hopfG_cmp {s t : ℝ} (hs : 0 < s) (hst : s < t) (ht : t ≤ tmax) :
    hopfG t * s ^ 4 < hopfG s * t ^ 4 := by
  have h := hopfG_gap hs hst ht
  have ht0 := hs.trans hst
  exact sub_pos.mp (lt_trans (mul_pos (sub_pos.mpr hst) (by positivity)) h)

private lemma hopfG_bounds {N : ℝ} {P : State} (hn : 0 < N) (he : IsPosEquilibrium N P) :
    ∃ t : ℝ, 0 < t ∧ t < tmax ∧ P = Peq t ∧ N = Nfun t := by
  obtain ⟨t, ht, hb, hp, hn'⟩ := param_of_isPosEquilibrium he
  exact ⟨t, ht, lt_tmax_of_Nfun_pos ht hb (hn' ▸ hn), hp, hn'⟩

/-- A zero of the determinant separates the whole branch into strict sign regions. -/
theorem rh_separates {N₀ N : ℝ} {P₀ P : State} (h₀ : 0 < N₀) (he₀ : IsPosEquilibrium N₀ P₀)
    (hr : routhHurwitz P₀ = 0) (hn : 0 < N) (he : IsPosEquilibrium N P) :
    (N₀ < N → 0 < routhHurwitz P) ∧ (N < N₀ → routhHurwitz P < 0) := by
  obtain ⟨s, hs, hsb, rfl, rfl⟩ := hopfG_bounds h₀ he₀
  obtain ⟨t, ht, htb, rfl, rfl⟩ := hopfG_bounds hn he
  have hz : hopfG s = 0 := by rw [← hopfG_eq hs.le, hr, zero_mul]
  have hp := Dt_pos ht.le
  constructor
  · intro hlt
    have hts : t < s := lt_of_not_ge fun h => hlt.not_ge (Nfun_antitone hs.le h htb.le)
    have h := hopfG_cmp ht hts hsb.le
    rw [hz, zero_mul, ← hopfG_eq ht.le] at h
    exact pos_of_mul_pos_left (pos_of_mul_pos_left h (by positivity)) (by positivity)
  · intro hlt
    have hst : s < t := lt_of_not_ge fun h => hlt.not_ge (Nfun_antitone ht.le h hsb.le)
    have h := hopfG_cmp hs hst htb.le
    rw [hz, zero_mul, ← hopfG_eq ht.le] at h
    exact neg_of_mul_neg_left (neg_of_mul_neg_left h (by positivity)) (by positivity)

theorem rh_pos_full (N₀ N : ℝ) (h0 : IsHopfThreshold N₀) (h1 : N₀ < N)
    (P : State) (hP : IsPosEquilibrium N P) : 0 < routhHurwitz P := by
  obtain ⟨P₀, he, hr⟩ := h0.2.2.1
  exact (rh_separates h0.1 he hr (h0.1.trans h1) hP).1 h1

theorem rh_neg_full (N₀ N : ℝ) (h0 : IsHopfThreshold N₀) (hn : 0 < N) (h1 : N < N₀)
    (P : State) (hP : IsPosEquilibrium N P) : routhHurwitz P < 0 := by
  obtain ⟨P₀, he, hr⟩ := h0.2.2.1
  exact (rh_separates h0.1 he hr hn hP).2 h1

theorem rh_zero_unique (N₀ N : ℝ) (h0 : IsHopfThreshold N₀) (hn : 0 < N)
    (P : State) (hP : IsPosEquilibrium N P) (hr : routhHurwitz P = 0) : N = N₀ := by
  rcases lt_trichotomy N N₀ with lt | eq | gt
  · exact False.elim ((rh_neg_full N₀ N h0 hn lt P hP).ne hr)
  · exact eq
  · exact False.elim ((rh_pos_full N₀ N h0 gt P hP).ne' hr)


-- Exact rational isolation of the crossing.
set_option maxHeartbeats 2000000 in
theorem hopf_enclosure {N₀ : ℝ} (h0 : IsHopfThreshold N₀) :
    819194611143281390411/1000000000000000000000000 < N₀ ∧ N₀ < 819194611143281390412/1000000000000000000000000 := by
  obtain ⟨P₀, he, hz⟩ := h0.2.2.1
  obtain ⟨t, ht, htm, rfl, heq⟩ := hopfG_bounds h0.1 he
  rw [heq]
  have hg : hopfG t = 0 := by rw [← hopfG_eq ht.le, hz, zero_mul]
  let l : ℝ := 67038217563270545749400/1000000000000000000000000
  let u : ℝ := 67038217563270545749401/1000000000000000000000000
  have hl : 0 < l := by unfold l; norm_num
  have hu : u < tmax := by unfold u tmax; norm_num
  have hlp : 0 < hopfG l := by unfold hopfG l; norm_num
  have hun : hopfG u < 0 := by unfold hopfG u; norm_num
  have htl : l ≤ t := by
    by_contra! h
    have h' := hopfG_cmp ht h (by unfold l tmax; norm_num)
    rw [hg, zero_mul] at h'
    exact (mul_pos hlp (pow_pos ht 4)).not_ge h'.le
  have htu : t ≤ u := by
    by_contra! h
    have h' := hopfG_cmp (s:=u) (by unfold u; norm_num) h htm.le
    rw [hg, zero_mul] at h'
    exact (mul_neg_of_neg_of_pos hun (pow_pos ht 4)).not_ge h'.le
  constructor
  · exact lt_of_lt_of_le (by unfold Nfun Vt Dt kk u; norm_num) (Nfun_antitone ht.le htu hu.le)
  · exact lt_of_le_of_lt (Nfun_antitone hl.le htl htm.le) (by unfold Nfun Vt Dt kk l; norm_num)

private lemma hopfD_lower {x : ℝ} (hx : 1/20 ≤ x) : 600 ≤ Dt x := by
  unfold Dt kk
  nlinarith [sq_nonneg x]

private lemma hopfD_upper {x : ℝ} (hx : 1/20 ≤ x) (hm : x ≤ tmax) : Dt x ≤ 14000*x := by
  have h8 : x ≤ 2/25 := hm.trans (by unfold tmax; norm_num)
  have hx0 : 0 < x := lt_of_lt_of_le (by norm_num) hx
  unfold Dt kk
  nlinarith [mul_le_mul_of_nonneg_left h8 hx0.le]

private lemma hopf_t_lower {x : ℝ} (hx : 0 < x) (hn : Nfun x ≤ 1/500) : 1/20 ≤ x := by
  by_contra! h
  have he : 1/500 < Nfun (1/20) := by unfold Nfun Vt Dt kk; norm_num
  exact he.not_ge ((Nfun_antitone hx.le h.le (by unfold tmax; norm_num)).trans hn)

set_option maxHeartbeats 1000000 in
private lemma hopfN_gap {s t : ℝ} (hs : 1/20 ≤ s) (hst : s < t) (ht : t ≤ tmax) :
    3 * (Nfun s - Nfun t) < t-s := by
  have hs0 : 0 < s := lt_of_lt_of_le (by norm_num) hs
  have ht0 := hs0.trans hst
  have ht8 : t ≤ 2/25 := ht.trans (by unfold tmax; norm_num)
  have hs8 := hst.le.trans ht8
  let L : ℝ := 20179398603575796827/225806000000000
      + 1003976450401307998063067/11290300000000000000*(s+t)
      - 8436564187778870905642419/1612900000000000000*s*t
  have hu : 3 * L < Dt s * Dt t := by
    refine lt_of_lt_of_le ?_ (mul_le_mul (hopfD_lower hs) (hopfD_lower (hs.trans hst.le))
      (by norm_num) (Dt_pos hs0.le).le)
    unfold L
    linarith only [hs8, ht8, mul_pos hs0 ht0]
  have hd : (Nfun s - Nfun t) * (Dt s * Dt t) = (t-s)*L := by
    have h1 := Vt_mul_Dt hs0.le
    have h2 := Vt_mul_Dt ht0.le
    unfold Nfun
    rw [show ∀ a b : ℝ, (Vt s * a - Vt t * b) * (Dt s * Dt t) =
        Vt s * Dt s * a * Dt t - Vt t * Dt t * b * Dt s from fun _ _ => by ring, h1, h2]
    unfold Dt kk L
    ring
  apply lt_of_mul_lt_mul_right _ (mul_pos (Dt_pos hs0.le) (Dt_pos ht0.le)).le
  rw [mul_assoc, hd, mul_left_comm]
  exact mul_lt_mul_of_pos_left hu (sub_pos.mpr hst)

private lemma hopf_convert {x y r z : ℝ} (hx : 1/20 ≤ x) (hm : x ≤ tmax)
    (hy : 0 < y) (hr : 0 < r)
    (gap : r * (x^4 * y^4 * 31210740642228790896614480000000000000000000000000000000000000000000000000000000) < z * (Dt x ^ 4 * 16248823741268633328100000000000000000000000000000000000000) * y^4) :
    50000 * r < z := by
  have hx0 : 0 < x := lt_of_lt_of_le (by norm_num) hx
  have hd := Dt_pos hx0.le
  apply lt_of_mul_lt_mul_right _ (show 0 ≤ Dt x ^ 4 * 16248823741268633328100000000000000000000000000000000000000 * y^4 by positivity)
  rw [← mul_assoc z]
  calc
    _ ≤ 50000 * r * ((14000*x)^4 * 16248823741268633328100000000000000000000000000000000000000 * y^4) := by gcongr; exact hopfD_upper hx hm
    _ = r * (x^4 * y^4 * 31210740642228790896614480000000000000000000000000000000000000000000000000000000) := by ring
    _ < _ := gap

/-- On the near-threshold interval the sign has an explicit linear margin in N. -/
theorem rh_linear (N₀ N : ℝ) (h0 : IsHopfThreshold N₀) (hn : 0 < N)
    (hu : N ≤ 1/500) (P : State) (hP : IsPosEquilibrium N P) :
    (N₀ < N → 150000 * (N - N₀) < routhHurwitz P) ∧
    (N < N₀ → 150000 * (N₀ - N) < -routhHurwitz P) := by
  obtain ⟨P₀, he, hz⟩ := h0.2.2.1
  obtain ⟨t, ht, htm, rfl, heq⟩ := hopfG_bounds h0.1 he
  obtain ⟨s, hs, hsm, rfl, hsq⟩ := hopfG_bounds hn hP
  have hg : hopfG t = 0 := by rw [← hopfG_eq ht.le, hz, zero_mul]
  have ht1 := hopf_t_lower ht (by rw [← heq]; linarith only [(hopf_enclosure h0).2])
  have hs1 := hopf_t_lower hs (by rw [← hsq]; exact hu)
  rw [hsq, heq]
  constructor
  · intro hlt
    have hst : s < t := lt_of_not_ge fun h => hlt.not_ge (Nfun_antitone ht.le h hsm.le)
    have h := hopfG_gap hs hst htm.le
    rw [hg, zero_mul, sub_zero, ← hopfG_eq hs.le] at h
    have h' := hopf_convert hs1 hsm.le ht (sub_pos.mpr hst) h
    linarith only [h', hopfN_gap hs1 hst htm.le]
  · intro hlt
    have hts : t < s := lt_of_not_ge fun h => hlt.not_ge (Nfun_antitone hs.le h htm.le)
    have h := hopfG_gap ht hts hsm.le
    rw [hg, zero_mul, zero_sub, ← hopfG_eq hs.le, mul_comm (t^4) (s^4),
      ← neg_mul, ← neg_mul] at h
    have h' := hopf_convert hs1 hsm.le ht (sub_pos.mpr hts) h
    linarith only [h', hopfN_gap ht1 hts hsm.le]

lemma rh_pos (N₀ N : ℝ) (h0 : IsHopfThreshold N₀) (h1 : N₀ < N) (h2 : N ≤ 1/500)
    (P : State) (hP : IsPosEquilibrium N P) : 0 < routhHurwitz P := by
  exact lt_trans (mul_pos (by norm_num) (sub_pos.mpr h1))
    ((rh_linear N₀ N h0 (h0.1.trans h1) h2 P hP).1 h1)

theorem Nfun_strict {s t : ℝ} (hs : 0 ≤ s) (hst : s < t) (ht : t ≤ tmax) :
    Nfun t < Nfun s := by
  have ht0 := hs.trans hst.le
  have htb := lt_of_le_of_lt ht tmax_lt
  have vs := Vt_pos hs (hst.trans htb)
  have vt := Vt_pos ht0 htb
  have vd : Vt t < Vt s := by
    have dk : Dt s ≤ Dt t := by unfold Dt; have := kk_pos; gcongr
    apply lt_of_mul_lt_mul_right _ (Dt_pos hs).le
    calc
      _ ≤ Vt t * Dt t := mul_le_mul_of_nonneg_left dk vt.le
      _ < Vt s * Dt s := by rw [Vt_mul_Dt ht0, Vt_mul_Dt hs]; linarith
  have hw : 0 ≤ 741935 / 100000 - 301451 / 10000 * (322581 / 100000) * t := by
    unfold tmax at ht
    linarith
  unfold Nfun
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right vd.le hw)
    (mul_lt_mul_of_pos_left (by linarith) vs)

theorem eq_unique_all {N : ℝ} (hn : 0 < N) {P Q : State}
    (hp : IsPosEquilibrium N P) (hq : IsPosEquilibrium N Q) : P = Q := by
  obtain ⟨s, hs, hsb, rfl, hns⟩ := param_of_isPosEquilibrium hp
  obtain ⟨t, ht, htb, rfl, hnt⟩ := param_of_isPosEquilibrium hq
  have hsm := lt_tmax_of_Nfun_pos hs hsb (by rwa [← hns])
  have htm := lt_tmax_of_Nfun_pos ht htb (by rwa [← hnt])
  rcases lt_trichotomy s t with h | h | h
  · exact False.elim ((Nfun_strict hs.le h htm.le).ne (hnt.symm.trans hns))
  · rw [h]
  · exact False.elim ((Nfun_strict ht.le h hsm.le).ne (hns.symm.trans hnt))

theorem branch_unique {N : ℝ} (hn : 0 < N) (hv : N < δ_V) :
    ∃! P : State, IsPosEquilibrium N P := by
  have hc : ContinuousOn Nfun (Set.Icc 0 tmax) := by
    unfold Nfun
    exact (continuousOn_Vt.mono (fun _ h => h.1)).mul (by fun_prop)
  have hz : Nfun 0 = δ_V := by unfold Nfun Vt Dt δ_V; norm_num
  have hm : Nfun tmax = 0 := by unfold Nfun Vt Dt tmax kk; norm_num
  obtain ⟨t, ht, he⟩ := intermediate_value_Icc' (show 0 ≤ tmax by unfold tmax; norm_num) hc
    (show N ∈ Set.Icc (Nfun tmax) (Nfun 0) by rw [hz, hm]; exact ⟨hn.le,hv.le⟩)
  have ht0 : 0 < t := lt_of_le_of_ne ht.1 (by intro h; rw [← h, hz] at he; exact hv.ne he.symm)
  have hp := isPosEquilibrium_Peq ht0 (lt_of_le_of_lt ht.2 tmax_lt)
  rw [he] at hp
  exact ⟨Peq t, hp, fun _ h => eq_unique_all hn h hp⟩

theorem rh_at_threshold {N : ℝ} (h0 : IsHopfThreshold N) {P : State}
    (hp : IsPosEquilibrium N P) : routhHurwitz P = 0 := by
  obtain ⟨Q, hq, hr⟩ := h0.2.2.1
  rwa [eq_unique_all h0.1 hp hq]

open Polynomial
noncomputable def monic4 (a b f d : ℝ) : ℝ[X] :=
  X ^ 4 + C a * X ^ 3 + C b * X ^ 2 + C f * X + C d

noncomputable def delt3 (a b f d : ℝ) : ℝ := a*b*f - (f^2+a^2*d)

set_option maxHeartbeats 1600000 in
private theorem pos_sparse (u v i q e w l m : ℝ)
    (hu : 0 < u) (hv : 0 < v) (hi : 0 < i) (hq : 0 < q) (he : 0 < e)
    (hw : 0 < w) (hl : 0 < l) (hm : 0 < m) (h : 0 < q*w-u*m) :
    ∃ a b f d : ℝ, 0 < a ∧ 0 < b ∧ 0 < f ∧ 0 < d ∧
      (!![-u,-u,-u,-u; v,-q,-i,u; 0,l,-e,0; 0,m,0,-w] :
        Matrix (Fin 4) (Fin 4) ℝ).charpoly = monic4 a b f d := by
  let r := q*w-u*m
  have hr : 0 < r := h
  refine ⟨u+q+e+w, u*(q+e+w+v) + q*e + r + i*l + e*w,
    u*(q*e+r+i*l+e*w) + u*v*(e+w+l+m) + e*r + i*l*w,
    u*e*r + u*i*l*w + u*v*(e*w+l*w+e*m),
    by positivity, by positivity, by positivity, by positivity, ?_⟩
  rw [charpoly_sparse]
  unfold monic4 r
  congr 1
  · congr 1
    · congr 1
      · congr 1; congr 1; congr 1; ring
      · congr 1; congr 1; ring
    · congr 1; congr 1; ring
  · congr 1; ring

theorem jacobian_quartic {N : ℝ} {P : State} (hn : 0 < N) (he : IsPosEquilibrium N P) :
    ∃ a b f d : ℝ, 0 < a ∧ 0 < b ∧ 0 < f ∧ 0 < d ∧
      (jacobian P).charpoly = monic4 a b f d ∧ routhHurwitz P = delt3 a b f d := by
  have hu : 0 < U P := he.1 0
  have hi : 0 < I P := he.1 1
  have hh : 0 < E P := he.1 2
  have hv : 0 < V P := he.1 3
  have e0 : U P * (1 - I P - U P) - U P * V P - U P * E P = 0 := congrFun he.2 0
  have e1 : U P * V P - γ * I P * E P - δ_I * I P = 0 := congrFun he.2 1
  have e3 : N + α * δ_I * I P - δ_V * V P = 0 := congrFun he.2 3
  have hγ : 0 < γ := by unfold γ; norm_num
  have hd : 0 < δ_I := by unfold δ_I; norm_num
  have hq : 0 < γ * E P + δ_I := by positivity
  have h : 0 < (γ * E P + δ_I) * δ_V - U P * (α * δ_I) := by
    apply pos_of_mul_pos_left _ hv.le
    rw [show ((γ * E P + δ_I) * δ_V - U P * (α * δ_I)) * V P =
        (γ * E P + δ_I) * N by
          linear_combination -(α * δ_I) * e1 - (γ * E P + δ_I) * e3]
    exact mul_pos hq hn
  have hsum : 1 - I P - 2 * U P - V P - E P = -U P := by
    apply mul_left_cancel₀ hu.ne'
    linear_combination e0
  obtain ⟨a,b,f,d,ha,hb,hf,hd',hchar⟩ :=
    pos_sparse (U P) (V P) (γ * I P) (γ * E P + δ_I) δ_E δ_V c (α * δ_I)
      hu hv (by positivity) hq (by unfold δ_E; norm_num) (by unfold δ_V; norm_num)
      (by unfold c; norm_num) (by unfold α; positivity) h
  have hcp : (jacobian P).charpoly = monic4 a b f d := by
    unfold jacobian
    rw [hsum, show -γ * E P - δ_I = -(γ * E P + δ_I) by ring, neg_mul γ (I P)]
    exact hchar
  refine ⟨a,b,f,d,ha,hb,hf,hd',hcp,?_⟩
  unfold routhHurwitz
  rw [hcp]
  simp only [monic4, quartic_coeff_three, quartic_coeff_two, quartic_coeff_one, quartic_coeff_zero]
  rfl

noncomputable def shiftA (a x : ℝ) := a+4*x
noncomputable def shiftB (a b x : ℝ) := b+3*a*x+6*x^2
noncomputable def shiftF (a b f x : ℝ) := f+2*b*x+3*a*x^2+4*x^3
noncomputable def shiftD (a b f d x : ℝ) := d+f*x+b*x^2+a*x^3+x^4
noncomputable def shiftH (a b f d x : ℝ) :=
  delt3 (shiftA a x) (shiftB a b x) (shiftF a b f x) (shiftD a b f d x)

set_option maxHeartbeats 1200000 in
theorem monic4_eval (a b f d : ℝ) (z : ℂ) :
    aeval z (monic4 a b f d) = 0 ↔
    z.im^4 - shiftB a b z.re * z.im^2 + shiftD a b f d z.re = 0 ∧
    z.im * (shiftF a b f z.re - shiftA a z.re * z.im^2) = 0 := by
  rw [Complex.ext_iff]
  simp only [monic4, map_add, map_mul, map_one, aeval_X, aeval_C,
    (show ∀ r : ℝ, algebraMap ℝ ℂ r = (r : ℂ) from fun _ => rfl), pow_succ, pow_zero, Complex.add_re, Complex.add_im,
    Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.zero_re, Complex.zero_im, Complex.one_re, Complex.one_im]
  unfold shiftB shiftD shiftF shiftA
  ring_nf

set_option maxHeartbeats 1500000 in
theorem monic4_root_iff {a b f d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hf : 0 < f) (hd : 0 < d) (z : ℂ) (hx : 0 ≤ z.re) :
    aeval z (monic4 a b f d) = 0 ↔
      shiftH a b f d z.re = 0 ∧ z.im^2 = shiftF a b f z.re / shiftA a z.re := by
  rw [monic4_eval]
  have hA : 0 < shiftA a z.re := by unfold shiftA; positivity
  have hD : 0 < shiftD a b f d z.re := by unfold shiftD; positivity
  unfold shiftH delt3
  rw [eq_div_iff hA.ne']
  generalize shiftA a z.re = A at *
  generalize shiftB a b z.re = B at *
  generalize shiftF a b f z.re = F at *
  generalize shiftD a b f d z.re = D at *
  constructor
  · rintro ⟨he, hi⟩
    have hn : z.im ≠ 0 := by
      intro h
      rw [h] at he
      simp at he
      exact hD.ne' he
    have h := (mul_eq_zero.mp hi).resolve_left hn
    refine ⟨?_, by linarith only [h]⟩
    linear_combination -A^2 * he + (A*B - F - A*z.im^2)*h
  · rintro ⟨he, hi⟩
    refine ⟨?_, mul_eq_zero.mpr (Or.inr (by linarith only [hi]))⟩
    apply mul_left_cancel₀ (pow_ne_zero 2 hA.ne')
    linear_combination -he + (F + A*z.im^2 - A*B)*hi

theorem shiftH_zero (a b f d : ℝ) : shiftH a b f d 0 = delt3 a b f d := by
  simp [shiftH, shiftA, shiftB, shiftF, shiftD]

set_option maxHeartbeats 1800000 in
theorem shiftH_pos {a b f d x : ℝ} (ha : 0 < a) (hb : 0 < b) (hf : 0 < f)
    (hh : 0 ≤ delt3 a b f d) (hx : 0 < x) : 0 < shiftH a b f d x := by
  have hc : 0 ≤ b^2 - 4*d := by
    apply nonneg_of_mul_nonneg_right _ (pow_pos ha 2)
    unfold delt3 at hh
    nlinarith only [hh, sq_nonneg (a*b-2*f)]
  have hi : shiftH a b f d x = delt3 a b f d +
      (2*a^2*f + 2*a*(b^2-4*d))*x +
      (8*a^2*b + 4*a*f + 4*(b^2-4*d))*x^2 + (8*a^3+32*a*b)*x^3 +
      (48*a^2+32*b)*x^4 + 96*a*x^5 + 64*x^6 := by
    unfold shiftH shiftA shiftB shiftF shiftD delt3
    ring
  rw [hi]
  positivity

set_option maxHeartbeats 2200000 in
theorem shiftH_root {a b f d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hf : 0 < f) (hd : 0 < d) (hh : delt3 a b f d < 0) :
    ∃ x : ℝ, 0 < x ∧ shiftH a b f d x = 0 := by
  have h0 : shiftH a b f d 0 < 0 := by rw [shiftH_zero]; exact hh
  have h1 : 0 < shiftH a b f d (d+f+1) := by
    unfold shiftH shiftA shiftB shiftF shiftD delt3
    ring_nf
    positivity
  have hc : ContinuousOn (shiftH a b f d) (Set.Icc 0 (d+f+1)) := by
    unfold shiftH shiftA shiftB shiftF shiftD delt3
    fun_prop
  obtain ⟨x, hxm, hx⟩ := intermediate_value_Icc (by positivity) hc ⟨h0.le, h1.le⟩
  exact ⟨x, lt_of_le_of_ne hxm.1 (fun h => h0.ne (h.symm ▸ hx)), hx⟩

private lemma shiftH_incr {a b f d x y : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hf : 0 < f) (hx : 0 ≤ x) (hy : x < y)
    (hh : 0 ≤ shiftH a b f d x) : 0 < shiftH a b f d y := by
  have hA : 0 < shiftA a x := by unfold shiftA; positivity
  have hB : 0 < shiftB a b x := by unfold shiftB; positivity
  have hF : 0 < shiftF a b f x := by unfold shiftF; positivity
  have hs : shiftH (shiftA a x) (shiftB a b x) (shiftF a b f x) (shiftD a b f d x)
      (y-x) = shiftH a b f d y := by
    unfold shiftH shiftA shiftB shiftF shiftD
    congr 1 <;> ring
  rw [← hs]
  exact shiftH_pos hA hB hF hh (sub_pos.mpr hy)

set_option maxHeartbeats 1500000 in
private lemma quartic_simple {a b f d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hf : 0 < f) (hd : 0 < d) (z : ℂ) (hx : 0 ≤ z.re)
    (hr : aeval z (monic4 a b f d) = 0) :
    aeval z (derivative (monic4 a b f d)) ≠ 0 := by
  have hA : 0 < shiftA a z.re := by unfold shiftA; positivity
  have hF : 0 < shiftF a b f z.re := by unfold shiftF; positivity
  have h := (eq_div_iff hA.ne').mp (((monic4_root_iff ha hb hf hd z hx).mp hr).2)
  have he : (aeval z (derivative (monic4 a b f d))).re =
      shiftF a b f z.re - 3 * z.im^2 * shiftA a z.re := by
    simp only [monic4, derivative_C_mul, derivative_X, derivative_C, map_add, map_mul,
      map_one, map_zero, aeval_C,
      (show ∀ r : ℝ, algebraMap ℝ ℂ r = (r : ℂ) from fun _ => rfl),
      pow_succ, pow_zero, Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
      Complex.zero_re, Complex.one_re, Complex.one_im]
    unfold shiftF shiftA
    norm_num
    ring
  intro hzero
  rw [hzero, Complex.zero_re] at he
  linarith only [he, h, hF]

/-- A conjugate pair of simple roots is the whole closed right half-plane spectrum.
The pair has real part x and imaginary parts plus and minus y. -/
def RightPair (p : ℝ[X]) (x y : ℝ) : Prop :=
  0 < y ∧ ∀ z : ℂ, 0 ≤ z.re →
    (aeval z p = 0 ↔ z.re = x ∧ (z.im = y ∨ z.im = -y)) ∧
    (aeval z p = 0 → aeval z (derivative p) ≠ 0)

private lemma quartic_pair {a b f d x : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hf : 0 < f) (hd : 0 < d) (hx : 0 ≤ x) (hh : shiftH a b f d x = 0) :
    ∃ y : ℝ, RightPair (monic4 a b f d) x y := by
  have hq : 0 < shiftF a b f x / shiftA a x := by unfold shiftF shiftA; positivity
  refine ⟨Real.sqrt _, Real.sqrt_pos.mpr hq, ?_⟩
  intro z hz
  refine ⟨?_, quartic_simple ha hb hf hd z hz⟩
  rw [monic4_root_iff ha hb hf hd z hz]
  constructor
  · rintro ⟨he, him⟩
    have hxz : z.re = x := by
      rcases lt_trichotomy z.re x with h | h | h
      · exact False.elim ((shiftH_incr ha hb hf hz h he.ge).ne' hh)
      · exact h
      · exact False.elim ((shiftH_incr ha hb hf hx h hh.ge).ne' he)
    rw [hxz] at him
    exact ⟨hxz, sq_eq_sq_iff_eq_or_eq_neg.mp (him.trans (Real.sq_sqrt hq.le).symm)⟩
  · rintro ⟨h, h'⟩
    rw [h]
    exact ⟨hh, (sq_eq_sq_iff_eq_or_eq_neg.mpr h').trans (Real.sq_sqrt hq.le)⟩

theorem spectrum_above {N₀ N : ℝ} (h0 : IsHopfThreshold N₀) (hn : N₀ < N)
    {P : State} (hp : IsPosEquilibrium N P) :
    ∀ z : ℂ, aeval z (jacobian P).charpoly = 0 → z.re < 0 := by
  obtain ⟨a,b,f,d,ha,hb,hf,hd,hc,hr⟩ := jacobian_quartic (h0.1.trans hn) hp
  have h := rh_pos_full N₀ N h0 hn P hp
  rw [hr] at h
  rw [hc]
  intro z hz
  by_contra! hx
  have hzero := ((monic4_root_iff ha hb hf hd z hx).mp hz).1
  rcases hx.eq_or_lt with he | ht
  · rw [← he, shiftH_zero] at hzero
    exact h.ne' hzero
  · exact (shiftH_pos ha hb hf h.le ht).ne' hzero

theorem spectrum_threshold {N₀ : ℝ} (h0 : IsHopfThreshold N₀)
    {P : State} (hp : IsPosEquilibrium N₀ P) :
    ∃ y : ℝ, RightPair (jacobian P).charpoly 0 y := by
  obtain ⟨a,b,f,d,ha,hb,hf,hd,hc,hr⟩ := jacobian_quartic h0.1 hp
  rw [hc]
  exact quartic_pair ha hb hf hd le_rfl (by rw [shiftH_zero, ← hr, rh_at_threshold h0 hp])

theorem spectrum_below {N₀ N : ℝ} (h0 : IsHopfThreshold N₀) (hn : 0 < N) (hl : N < N₀)
    {P : State} (hp : IsPosEquilibrium N P) :
    ∃ x y : ℝ, 0 < x ∧ RightPair (jacobian P).charpoly x y := by
  obtain ⟨a,b,f,d,ha,hb,hf,hd,hc,hr⟩ := jacobian_quartic hn hp
  have h := rh_neg_full N₀ N h0 hn hl P hp
  rw [hr] at h
  obtain ⟨x,hx,hz⟩ := shiftH_root ha hb hf hd h
  obtain ⟨y,hy⟩ := quartic_pair ha hb hf hd hx.le hz
  rw [hc]
  exact ⟨x,y,hx,hy⟩

/-- Complete spectral classification of the positive equilibrium branch. -/
theorem spectral_classification :
    ∃ N₀ : ℝ, IsHopfThreshold N₀ ∧
      819194611143281390411/10^24 < N₀ ∧ N₀ < 819194611143281390412/10^24 ∧
      ∀ N : ℝ, 0 < N → N < δ_V →
        (∃! P : State, IsPosEquilibrium N P) ∧
        ∀ P : State, IsPosEquilibrium N P →
          (N₀ < N → ∀ z : ℂ, aeval z (jacobian P).charpoly = 0 → z.re < 0) ∧
          (N = N₀ → ∃ y : ℝ, RightPair (jacobian P).charpoly 0 y) ∧
          (N < N₀ → ∃ x y : ℝ, 0 < x ∧ RightPair (jacobian P).charpoly x y) := by
  obtain ⟨N₀,h0,_⟩ := exists_hopfThreshold
  obtain ⟨hl,hu⟩ := hopf_enclosure h0
  refine ⟨N₀,h0,by norm_num at hl ⊢; exact hl,by norm_num at hu ⊢; exact hu,?_⟩
  intro N hn hv
  refine ⟨branch_unique hn hv,?_⟩
  intro P hp
  refine ⟨fun h => spectrum_above h0 h hp, ?_, fun h => spectrum_below h0 hn h hp⟩
  rintro rfl
  exact spectrum_threshold h0 hp

end Bio.oncolytic_virotherapy_abernathy_conjecture
```
