# A clade closure test for 1-Dollo phylogeny

This is a proposed polynomial decision algorithm for complete binary matrices. It was posted as [desk note #3257](https://lefttosolve.com/api/desk/board?problem=persistent-phylogeny-1-dollo-complexity&since=3256) for independent review. The proof below concerns the unrestricted pattern of column supports, including containments. Formal acceptance on [Left to Solve](https://lefttosolve.com/biology/p/persistent-phylogeny-1-dollo-complexity) requires a Lean proof including the polynomial machine bound.

## Model

Let $X$ index the $n$ rows of a nonempty binary matrix with $m$ columns. The support of a column is the subset of rows with entry one. Write $F$ for the set of nonempty supports. Retain multiple rows as separate leaves, including identical rows. An all-zero column can be gained and then lost on the stem above the first branching. Reject matrices with no rows and reject ragged matrices under the conventions proposed in [PR 69](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/69). A nonempty list of length-zero rows is feasible.

A hierarchy $H$ is a family of nonempty subsets of $X$ that includes $X$ and the singletons. It is **laminar** if any two sets are disjoint or one contains the other. A laminar hierarchy is the clade family of a rooted tree, by attaching each proper clade to its least strict superset. A refinement retains all the old clades. A clade is the leaf set below a vertex.

A support $S$ can be displayed if $S=G$ or $S=G\setminus B$ with $G,B$ clades and $B$ strictly below $G$. This follows by reading the unique gain and optional loss edges. Conversely place the events on edges entering the indicated clades, with a stem to allow $G=X$. Subdivide edges if needed. Independent choices for all columns coexist, and refining the tree preserves every choice. Thus a matrix is feasible precisely when a single laminar hierarchy displays $F$. This uses the support description in [PR 311](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/311). Repeated rows can also be inserted by duplicating a leaf with the desired state, or removed by restriction.

## Two forced clades

Say that $C$ crosses $S$ if all three sets $C\cap S$, $C\setminus S$ and $S\setminus C$ are nonempty. For every required clade $C$ and support $S$ crossing it, require both

$$
C\cup S, \qquad C\setminus S.
$$

Repeat until nothing changes, failing as soon as two required clades cross. Call a successful fixed point **closed** for $F$.

**Necessity.** In any display containing $C$, the gain clade $G$ covers $S$, so it meets $C$ and extends outside it. Hence $C\subsetneq G$. The loss is necessary since $C\setminus S$ is nonempty. Its clade $B$ meets $C$ and cannot contain $C$, hence $B\subsetneq C$. As $S=G\setminus B$, the forced clades are exactly $G=C\cup S$ and $B=C\setminus S$. Inductively, every forced clade belongs to every display containing the original requirements.

**Immediate witnesses.** In a closed hierarchy every support that crosses any clade has a witness, since $(C\cup S)\setminus(C\setminus S)=S$. Subsequent refinements preserve this witness.

## Extension lemma

**If a display of $F$ exists, every laminar hierarchy closed for $F$ has a displaying refinement.**

Take any display $T$ of $F$ and a closed hierarchy $H$. The trees need not share any nontrivial clades. For each internal clade $A$ of $H$, choose one leaf in each of its children. Write $R_A$ for these representatives. Intersect every clade of $T$ with $R_A$, discarding empty intersections and duplicates. This is a hierarchy on $R_A$ because intersection with a fixed set preserves containment and disjointness. For any $S$ with $S\cap R_A\ne\varnothing$ it still displays $S\cap R_A$, by

$$
(G\setminus B)\cap R_A=(G\cap R_A)\setminus(B\cap R_A).
$$

An empty projected loss may be omitted. The projected gain is nonempty and the projected loss is strictly smaller whenever the projected support is nonempty.

Replace each representative in the restricted tree by the **entire** child of $A$ that it represents. That inserts a laminar family of unions of children at $A$. Do this at every internal clade. For nested attachment sites the insertions at the lower site lie within a single child at the higher site, so all insertions coexist. This gives a refinement of $H$.

If $S$ crosses some clade of $H$, its immediate witness survives. Otherwise take the smallest $H$-clade $A$ containing $S$. If $A$ is a singleton, $S=A$. In every other case $S$ is a union of children of $A$. In fact a child meeting $S$ cannot contain it by minimality and cannot cross it by assumption. Therefore the display of $S\cap R_A$ at $A$ lifts to an exact display of $S$. This proves the lemma. The unknown tree $T$ is used only in the existence proof.

## Algorithm

1. Start with the full leaf set and all singletons. They cross no support.
2. If every node has at most two children, accept. Otherwise choose a node with at least three children.
3. Try unordered pairs of its children. In a fresh copy of the hierarchy, require their union and compute closure. Discard the copy on failure. Keep the **first** successful copy and return to step 2. Reject if all pairs fail.

In a feasible instance the extension lemma supplies a displaying refinement at the start of every round. Resolve remaining multifurcations arbitrarily in that refinement. Its binary tree between the chosen parent and the old children has a sibling pair of old children, since a deepest internal vertex has two leaf children. The union of that pair belongs to the displaying refinement. Necessity ensures this trial succeeds if reached. Any other successful trial is equally safe by the extension lemma, applied afresh to the resulting hierarchy.

Each successful round adds a proper new clade. A hierarchy on $n$ leaves has at most $2n-1$ nonempty clades by counting edges and using at least two children per internal node. Thus at most $\max(0,n-2)$ rounds can succeed. At acceptance, a support crossing no clade is itself a clade. Its smallest containing node is a leaf or it must use both children in full. The other supports already have immediate witnesses. This proves both directions.

## Work bound

Store clades and supports as bit vectors of length $n$. Append a new clade to a queue only once, checking equality and crossing against fewer than $2n$ existing clades before insertion. The test for one proposed insertion takes $O(n^2)$ bit inspections. Each trial processes at most $2n-1$ new clades. Each newly processed clade scans $m$ supports and proposes at most two insertions per support. Existing clades were already processed, since the crossing rule examines one clade and one fixed input support. Thus one trial costs $O((m+1)n^3)$ bit inspections. There are $O(n^2)$ trials per round and $O(n)$ rounds including a possible final failure. Computing all parent links by finding least strict supersets is within the same overall bound of $O((m+1)n^6)$ bit inspections. A direct implementation can keep the input and a constant number of hierarchy copies in $O(mn+n^2)$ bits apart from index bookkeeping. All accesses can be implemented with polynomially many tape scans. This is a paper bound. The verification contract separately requires a formal machine construction.

## Context

[Bonizzoni et al.](https://arxiv.org/abs/2507.18281) studied the maximal-character case. [Feng and El-Kebir](https://pmc.ncbi.nlm.nih.gov/articles/PMC13471185/) give the linear-tree result and discuss the general problem. An earlier [general polynomial-time claim](https://arxiv.org/abs/1611.01017) uses a different graph-based method. [PR 262](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/262) covers a fixed-topology test and a two-positive special case. The argument here can be checked directly from the clade representation. It makes no claim about the correctness of that other method.

Developed with OpenAI Codex (GPT-6).

## Executable Lean development

The standalone Lean file below uses the three tree definitions in [@mt211211's proposed statement](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/69) at commit `d1bfe86beef58c972a9e8490ac538395d078f9d8`. The definitions are copied locally for this comparison while the statement awaits review. The checked theorem is

```lean
DolloClosure.decideDollo_correct (rows : List (List Bool)) :
  Bio.Dollo1.OneDollo rows ↔ DolloClosure.decideDollo rows = true
```

The formal code uses disjoint pairs of clades and stops as soon as the current hierarchy displays every support. This avoids a separate test for binary branching. If the current family is insufficient, take a minimal missing clade in a displaying refinement. Two maximal old parts within it have a new union compatible with the refinement. Hence some trial works. A nonempty laminar clade is the least container of a pair of leaves, allowing a repeated leaf. This gives a formal bound of $n^2+1$ clades including the empty set, which represents a null loss. Both loops receive $n^2+2$ units of fuel. This coarser bound suffices to prove termination.

The formal search uses unpruned lists and checks a proposed display by examining gain and loss pairs. Testing every disjoint clade pair leaves the candidate count polynomial. The two-sets-at-once insertion can repeat an existing clade, but every successful insertion step adds at least one new distinct clade. Over an accepted trajectory the list therefore has polynomial length. The theorem proves logical correctness on all bit matrices. A proof of `TM2ComputableInPolyTime` for the serialization in PR 69 remains outstanding.

## Replay and scope

This is a partial research note. It does not submit a proof of the full complexity statement, which additionally needs the polynomial machine bound. The final code block is a standalone Lean source for the pinned Mathlib and Lean 4.33.1 environment. Copy the contents into OneDollo.lean and run `lake env lean OneDollo.lean`. The output includes the theorem signature and its axiom dependencies. The replay returned only propext, Classical.choice and Quot.sound. No placeholder theorem from the proposed statement is used.

Uses: PR 69 for the model definitions, PR 311 for the clade representation, desk #3251 and #3257. The unnumbered construction has a separate stem for zero columns. The node numbers are obtained from an order refining descent. Repeated labels are allowed. For the reverse direction, a representative leaf is chosen for each row and clades are restricted to those representatives.

```lean
import Mathlib

/- 1-Dollo decision algorithm for the definitions proposed in PR 69.
   Developed by @ururk with OpenAI Codex, GPT-6. Desk note 3257.
   This checks logical correctness. It does not formalize a TM2 time bound. -/
set_option autoImplicit false
set_option relaxedAutoImplicit false

-- Closure
/-
  Structural part of the 1-Dollo recognition argument (desk #3257).
  Predicates are sets of leaves. The empty set is included as the null loss.
  This file uses Lean core only.
-/
set_option autoImplicit false

namespace DolloClosure

abbrev Cluster (α : Type) := α → Prop
abbrev Family (α : Type) := Cluster α → Prop
variable {α : Type}

def sub (a b : Cluster α) : Prop := ∀ x, a x → b x
def strict (a b : Cluster α) : Prop := sub a b ∧ ¬ sub b a
def apart (a b : Cluster α) : Prop := ∀ x, a x → b x → False
def joinC (a b : Cluster α) : Cluster α := fun x => a x ∨ b x
def minus (a b : Cluster α) : Cluster α := fun x => a x ∧ ¬ b x
def emptyC : Cluster α := fun _ => False
def fullC : Cluster α := fun _ => True
def nested (a b : Cluster α) : Prop := sub a b ∨ sub b a ∨ apart a b
def laminar (H : Family α) : Prop :=
  ∀ ⦃a b⦄, H a → H b → nested a b

def crosses (a b : Cluster α) : Prop :=
  (∃ x, a x ∧ b x) ∧ (∃ x, a x ∧ ¬ b x) ∧ (∃ x, b x ∧ ¬ a x)

def displays (H : Family α) (s : Cluster α) : Prop :=
  ∃ g b, H g ∧ H b ∧ sub b g ∧ s = minus g b
def fits (H F : Family α) : Prop := ∀ ⦃s⦄, F s → displays H s
def closed (H F : Family α) : Prop :=
  ∀ ⦃c s⦄, H c → F s → crosses c s → H (joinC c s) ∧ H (minus c s)

variable {a b c g s : Cluster α} {H T F : Family α}

theorem sub.trans (h : sub a b) (k : sub b c) : sub a c :=
  fun x hx => k x (h x hx)

theorem nested.symm (h : nested a b) : nested b a := by
  rcases h with h | h | h
  · exact Or.inr (Or.inl h)
  · exact Or.inl h
  · exact Or.inr (Or.inr (fun x y z => h x z y))

theorem noncross (h : ¬ crosses a b) : nested a b := by
  classical
  by_cases u : sub a b
  · exact Or.inl u
  by_cases v : sub b a
  · exact Or.inr (Or.inl v)
  right
  right
  intro x hx hy
  apply h
  refine ⟨⟨x,hx,hy⟩,?_,?_⟩
  · exact Classical.byContradiction (fun k =>
      u (fun i hi => Classical.byContradiction (fun hj => k ⟨i,hi,hj⟩)))
  · exact Classical.byContradiction (fun k =>
      v (fun i hi => Classical.byContradiction (fun hj => k ⟨i,hi,hj⟩)))

/-- The two proposed clades have to be in every display containing c. -/
theorem forced (hl : laminar H) (hc : H c) (hs : displays H s)
    (h : crosses c s) : H (joinC c s) ∧ H (minus c s) := by
  classical
  rcases hs with ⟨g,b,hg,hb,hbg,rfl⟩
  rcases h with ⟨⟨x,cx,gx,nbx⟩,⟨y,cy,nsy⟩,⟨z,⟨gz,nbz⟩,ncz⟩⟩
  have cg : sub c g := by
    rcases hl hc hg with u | u | u
    · exact u
    · exact False.elim (ncz (u z gz))
    · exact False.elim (u x cx gx)
  have by' : b y := Classical.byContradiction (fun nby => nsy ⟨cg y cy,nby⟩)
  have bc : sub b c := by
    rcases hl hb hc with u | u | u
    · exact u
    · exact False.elim (nbx (u x cx))
    · exact False.elim (u y by' cy)
  have eqG : joinC c (minus g b) = g := by
    funext i
    apply propext
    constructor
    · intro h
      exact h.elim (cg i) (fun k => k.1)
    · intro gi
      by_cases bi : b i
      · exact Or.inl (bc i bi)
      · exact Or.inr ⟨gi,bi⟩
  have eqB : minus c (minus g b) = b := by
    funext i
    apply propext
    constructor
    · exact fun h => Classical.byContradiction (fun nbi => h.2 ⟨cg i h.1,nbi⟩)
    · exact fun bi => ⟨bc i bi,fun k => k.2 bi⟩
  rw [eqG,eqB]
  exact ⟨hg,hb⟩

theorem closed_of_fits (hl : laminar H) (hf : fits H F) : closed H F :=
  fun _ _ hc hs hx => forced hl hc (hf hs) hx

/-- Leaves in a common proper subclade of a belong to the same child of a. -/
def sameChild (H : Family α) (a : Cluster α) (x y : α) : Prop :=
  x = y ∨ ∃ b, H b ∧ strict b a ∧ b x ∧ b y

noncomputable def rep (H : Family α) (a : Cluster α) (x : α) : α :=
  Classical.choose (show ∃ y, sameChild H a x y from ⟨x,Or.inl rfl⟩)

theorem rep_spec (H : Family α) (a : Cluster α) (x : α) :
    sameChild H a x (rep H a x) :=
  Classical.choose_spec (show ∃ y, sameChild H a x y from ⟨x,Or.inl rfl⟩)

theorem sameChild_move (hl : laminar H) (hb : H b) (hba : strict b a)
    {x y z : α} (bx : b x) (by' : b y) (h : sameChild H a x z) :
    sameChild H a y z := by
  rcases h with rfl | ⟨d,hd,hda,dx,dz⟩
  · exact Or.inr ⟨b,hb,hba,by',bx⟩
  rcases hl hb hd with u | u | u
  · exact Or.inr ⟨d,hd,hda,u y by',dz⟩
  · exact Or.inr ⟨b,hb,hba,by',u z dz⟩
  · exact False.elim (u x bx dx)

theorem rep_equal (hl : laminar H) (hb : H b) (hba : strict b a)
    {x y : α} (bx : b x) (by' : b y) : rep H a x = rep H a y := by
  have eq : sameChild H a x = sameChild H a y := by
    funext z
    exact propext ⟨sameChild_move hl hb hba bx by',sameChild_move hl hb hba by' bx⟩
  unfold rep
  simp only [eq]

def liftC (H : Family α) (a t : Cluster α) : Cluster α :=
  fun x => a x ∧ t (rep H a x)

def expand (H T : Family α) : Family α :=
  fun u => ∃ a t, H a ∧ T t ∧ u = liftC H a t

theorem lift_nested (H : Family α) (a : Cluster α) (h : nested b c) :
    nested (liftC H a b) (liftC H a c) := by
  rcases h with h | h | h
  · exact Or.inl (fun _ hx => ⟨hx.1,h _ hx.2⟩)
  · exact Or.inr (Or.inl (fun _ hx => ⟨hx.1,h _ hx.2⟩))
  · exact Or.inr (Or.inr (fun _ hx hy => h _ hx.2 hy.2))

theorem lift_below (hl : laminar H) (hb : H b) (hba : strict b a)
    (u v : Cluster α) : nested (liftC H b u) (liftC H a v) := by
  classical
  by_cases h : ∃ x, b x ∧ v (rep H a x)
  · obtain ⟨x,bx,vx⟩ := h
    left
    intro y hy
    have e := rep_equal hl hb hba bx hy.1
    exact ⟨hba.1 y hy.1,e ▸ vx⟩
  · exact Or.inr (Or.inr (fun x hx hy => h ⟨x,hx.1,hy.2⟩))

theorem expand_laminar (hl : laminar H) (tl : laminar T) :
    laminar (expand H T) := by
  classical
  rintro _ _ ⟨a,u,ha,hu,rfl⟩ ⟨b,v,hb,hv,rfl⟩
  rcases hl ha hb with ab | ba | d
  · by_cases ba : sub b a
    · have e : a = b := funext (fun x => propext ⟨ab x,ba x⟩)
      subst b
      exact lift_nested H a (tl hu hv)
    · exact lift_below hl ha ⟨ab,ba⟩ u v
  · by_cases ab : sub a b
    · have e : a = b := funext (fun x => propext ⟨ab x,ba x⟩)
      subst b
      exact lift_nested H a (tl hu hv)
    · exact nested.symm (lift_below hl hb ⟨ba,ab⟩ v u)
  · exact Or.inr (Or.inr (fun x hx hy => d x hx.1 hy.1))

theorem expand_keeps (ht : T fullC) (ha : H a) : expand H T a := by
  refine ⟨a,fullC,ha,ht,?_⟩
  funext i
  exact propext ⟨fun h => ⟨h,True.intro⟩,fun h => h.1⟩

def leastAbove (H : Family α) (s a : Cluster α) : Prop :=
  H a ∧ sub s a ∧ ∀ ⦃b⦄, H b → sub s b → sub a b

/-- Find a minimum container for a nonempty support in a finite hierarchy. -/
theorem least_list (hl : laminar H) (hs : ∃ x, s x)
    (l : List (Cluster α)) (ha : H a) (sa : sub s a) :
    ∃ b, H b ∧ sub s b ∧ sub b a ∧
        ∀ c ∈ l, H c → sub s c → sub b c := by
  classical
  induction l generalizing a with
  | nil =>
    exact ⟨a,ha,sa,fun _ h => h,by intro c hc; cases hc⟩
  | cons c l ih =>
    have step : ∃ d, H d ∧ sub s d ∧ sub d a ∧ (H c → sub s c → sub d c) := by
      by_cases good : H c ∧ sub s c
      · rcases hl ha good.1 with ac | ca | dis
        · exact ⟨a,ha,sa,fun _ h => h,fun _ _ => ac⟩
        · exact ⟨c,good.1,good.2,ca,fun _ _ _ h => h⟩
        · obtain ⟨x,hx⟩ := hs
          exact False.elim (dis x (sa x hx) (good.2 x hx))
      · exact ⟨a,ha,sa,fun _ h => h,fun hc sc => False.elim (good ⟨hc,sc⟩)⟩
    obtain ⟨d,hd,sd,da,dc⟩ := step
    obtain ⟨b,hb,sb,bd,small⟩ := ih hd sd
    refine ⟨b,hb,sb,bd.trans da,?_⟩
    intro u hu hU su
    rcases List.mem_cons.mp hu with rfl | mem
    · exact bd.trans (dc hU su)
    · exact small u mem hU su

def finiteFamily (H : Family α) : Prop :=
  ∃ l : List (Cluster α), ∀ ⦃a⦄, H a → a ∈ l

theorem least_exists (hl : laminar H) (ht : H fullC) (hf : finiteFamily H)
    (hs : ∃ x, s x) : ∃ a, leastAbove H s a := by
  obtain ⟨l,mem⟩ := hf
  obtain ⟨a,ha,sa,_,small⟩ := least_list hl hs l ht (fun _ _ => True.intro)
  exact ⟨a,ha,sa,fun b hb sb => small b (mem hb) hb sb⟩

/-- A support crossing no clade is constant on the children of its least container. -/
theorem lift_exact (ha : leastAbove H s a)
    (hn : ∀ ⦃d⦄, H d → ¬ crosses d s) : s = liftC H a s := by
  funext x
  apply propext
  change s x ↔ a x ∧ s (rep H a x)
  have same : s x ↔ s (rep H a x) := by
    rcases rep_spec H a x with e | ⟨d,hd,da,dx,dy⟩
    · exact iff_of_eq (congrArg s e)
    rcases noncross (hn hd) with ds | sd | dis
    · exact ⟨fun _ => ds _ dy,fun _ => ds _ dx⟩
    · exact False.elim (da.2 (ha.2.2 hd sd))
    · exact ⟨fun sx => False.elim (dis x dx sx),fun sy => False.elim (dis _ dy sy)⟩
  exact ⟨fun sx => ⟨ha.2.1 _ sx,same.mp sx⟩,fun h => same.mpr h.2⟩

theorem lift_display (ha : H a) (hs : displays T s) :
    displays (expand H T) (liftC H a s) := by
  rcases hs with ⟨g,b,hg,hb,bg,rfl⟩
  refine ⟨liftC H a g,liftC H a b,⟨a,g,ha,hg,rfl⟩,⟨a,b,ha,hb,rfl⟩,
    fun _ h => ⟨h.1,bg _ h.2⟩,?_⟩
  funext i
  apply propext
  constructor
  · exact fun h => ⟨⟨h.1,h.2.1⟩,fun k => h.2.2 k.2⟩
  · exact fun h => ⟨h.1.1,h.1.2,fun k => h.2 ⟨h.1.1,k⟩⟩

theorem crossed_display (hc : H c) (hs : F s) (cl : closed H F)
    (x : crosses c s) : displays H s := by
  obtain ⟨hg,hb⟩ := cl hc hs x
  refine ⟨_,_,hg,hb,fun _ h => Or.inl h.1,?_⟩
  funext i
  apply propext
  constructor
  · exact fun h => ⟨Or.inr h,fun k => k.2 h⟩
  · intro h
    rcases h.1 with ci | si
    · exact Classical.byContradiction (fun ns => h.2 ⟨ci,ns⟩)
    · exact si

theorem expand_fits (hl : laminar H) (ht : H fullC) (hf : finiteFamily H)
    (cl : closed H F) (tt : T fullC) (tf : fits T F) : fits (expand H T) F := by
  classical
  intro s hs
  by_cases h : ∃ c, H c ∧ crosses c s
  · obtain ⟨c,hc,x⟩ := h
    obtain ⟨g,b,hg,hb,bg,e⟩ := crossed_display hc hs cl x
    exact ⟨g,b,expand_keeps tt hg,expand_keeps tt hb,bg,e⟩
  have hn : ∀ ⦃d⦄, H d → ¬ crosses d s := fun d hd x => h ⟨d,hd,x⟩
  by_cases p : ∃ x, s x
  · obtain ⟨a,ha⟩ := least_exists hl ht hf p
    have good := lift_display ha.1 (tf hs)
    exact (lift_exact ha hn).symm ▸ good
  · refine ⟨fullC,fullC,expand_keeps tt ht,expand_keeps tt ht,fun _ u => u,?_⟩
    funext x
    exact propext ⟨fun sx => False.elim (p ⟨x,sx⟩),fun u => False.elim (u.2 u.1)⟩

/-- Any closed finite laminar family can be imposed on a yes-instance. -/
theorem extension (hl : laminar H) (ht : H fullC) (hf : finiteFamily H)
    (cl : closed H F) (tl : laminar T) (tt : T fullC) (tf : fits T F) :
    ∃ K : Family α, laminar K ∧ (∀ ⦃a⦄, H a → K a) ∧ fits K F :=
  ⟨expand H T,expand_laminar hl tl,fun _ ha => expand_keeps tt ha,
   expand_fits hl ht hf cl tt tf⟩

end DolloClosure

namespace DolloClosure
variable {α : Type} {H K T F : Family α} {a b c : Cluster α}

def contains (K H : Family α) : Prop := ∀ ⦃d⦄, H d → K d

def singletonC (x : α) : Cluster α := fun y => y = x

def anchors (H : Family α) : Prop :=
  H fullC ∧ H emptyC ∧ ∀ x, H (singletonC x)

def feasible (F : Family α) : Prop :=
  ∃ T, finiteFamily T ∧ laminar T ∧ anchors T ∧ fits T F

def valid (H F : Family α) : Prop :=
  finiteFamily H ∧ laminar H ∧ anchors H ∧ closed H F

theorem finite_expand (hf : finiteFamily H) (tf : finiteFamily T) :
    finiteFamily (expand H T) := by
  obtain ⟨xs,hx⟩ := hf
  obtain ⟨ys,hy⟩ := tf
  refine ⟨xs.flatMap (fun a => ys.map (liftC H a)),?_⟩
  rintro _ ⟨a,t,ha,ht,rfl⟩
  exact List.mem_flatMap.mpr ⟨a,hx ha,List.mem_map.mpr ⟨t,hy ht,rfl⟩⟩

theorem supported (hv : valid H F) (yes : feasible F) :
    ∃ K, finiteFamily K ∧ laminar K ∧ contains K H ∧ fits K F := by
  obtain ⟨hf,hl,ha,cl⟩ := hv
  obtain ⟨T,tf,tl,ta,fit⟩ := yes
  exact ⟨expand H T,finite_expand hf tf,expand_laminar hl tl,
    fun _ h => expand_keeps ta.1 h,expand_fits hl ha.1 hf cl ta.1 fit⟩

/-- A finite strict transitive order has a minimal element below a given point. -/
theorem minimal_aux {β : Type} (r : β → β → Prop)
    (tr : ∀ ⦃x y z⦄, r x y → r y z → r x z) (ir : ∀ x, ¬ r x x)
    (p : β → Prop) (l : List β) {x : β} (px : p x) :
    ∃ y, p y ∧ (y = x ∨ r y x) ∧ ∀ z ∈ l, p z → ¬ r z y := by
  classical
  induction l generalizing x with
  | nil => exact ⟨x,px,Or.inl rfl,by intro z hz; cases hz⟩
  | cons a l ih =>
    by_cases good : p a ∧ r a x
    · obtain ⟨y,py,h,m⟩ := ih good.1
      refine ⟨y,py,Or.inr ?_,?_⟩
      · rcases h with rfl | ya
        · exact good.2
        · exact tr ya good.2
      · intro z hz pz zy
        rcases List.mem_cons.mp hz with rfl | mem
        · rcases h with rfl | ya
          · exact ir _ zy
          · exact ir _ (tr zy ya)
        · exact m z mem pz zy
    · obtain ⟨y,py,h,m⟩ := ih px
      refine ⟨y,py,h,?_⟩
      intro z hz pz zy
      rcases List.mem_cons.mp hz with rfl | mem
      · apply good
        refine ⟨pz,?_⟩
        rcases h with rfl | yx
        · exact zy
        · exact tr zy yx
      · exact m z mem pz zy

theorem strict.trans (ab : strict a b) (bc : strict b c) : strict a c :=
  ⟨ab.1.trans bc.1,fun ca => ab.2 (bc.1.trans ca)⟩

theorem strict_irrefl (a : Cluster α) : ¬ strict a a := fun h => h.2 h.1

theorem below_missing (kf : finiteFamily K) (ka : K a) (na : ¬ H a) :
    ∃ d, K d ∧ ¬ H d ∧ ∀ ⦃e⦄, K e → strict e d → H e := by
  classical
  obtain ⟨l,mem⟩ := kf
  obtain ⟨d,⟨kd,nd⟩,_,m⟩ :=
    minimal_aux strict (fun _ _ _ => strict.trans) strict_irrefl
      (fun x => K x ∧ ¬ H x) l (x := a) ⟨ka,na⟩
  exact ⟨d,kd,nd,fun e ke ed => Classical.byContradiction
    (fun ne => m e (mem ke) ⟨ke,ne⟩ ed)⟩

def maximalWithin (H : Family α) (c a : Cluster α) : Prop :=
  H a ∧ sub a c ∧ ∀ ⦃d⦄, H d → sub d c → sub a d → sub d a

theorem choose_part (hf : finiteFamily H) (ha : anchors H) {x : α} (cx : c x) :
    ∃ d, maximalWithin H c d ∧ d x := by
  classical
  obtain ⟨l,mem⟩ := hf
  have single : sub (singletonC x) c := by
    intro y hy
    change y=x at hy
    exact hy.symm ▸ cx
  obtain ⟨d,⟨hd,dc,dx⟩,_,m⟩ :=
    minimal_aux (fun (a b : Cluster α) => strict b a)
      (fun _ _ _ u v => strict.trans v u) strict_irrefl
      (fun z => H z ∧ sub z c ∧ z x) l (x := singletonC x) ⟨ha.2.2 x,single,rfl⟩
  refine ⟨d,⟨hd,dc,?_⟩,dx⟩
  intro b hb bc db
  exact Classical.byContradiction (fun nbd =>
    m b (mem hb) ⟨hb,bc,db x dx⟩ ⟨db,nbd⟩)

theorem sub_equal (ab : sub a b) (ba : sub b a) : a = b :=
  funext (fun x => propext ⟨ab x,ba x⟩)

theorem maximal_split (hl : laminar H) (ma : maximalWithin H c a)
    (hb : H b) (bc : sub b c) : sub b a ∨ apart a b := by
  rcases hl ma.1 hb with ab | ba | d
  · exact Or.inl (ma.2.2 hb bc ab)
  · exact Or.inl ba
  · exact Or.inr d
end DolloClosure

namespace DolloClosure
variable {α : Type} {H K T F : Family α} {a b c : Cluster α}

def add (H : Family α) (a : Cluster α) : Family α :=
  fun b => H b ∨ b = a

theorem add_laminar (kl : laminar K) (ok : ∀ ⦃d⦄, K d → nested a d) :
    laminar (add K a) := by
  intro u v hu hv
  rcases hu with uK | rfl
  · rcases hv with vK | rfl
    · exact kl uK vK
    · exact (ok uK).symm
  · rcases hv with vK | rfl
    · exact ok vK
    · exact Or.inl (fun _ h => h)

theorem add_finite (kf : finiteFamily K) (a : Cluster α) : finiteFamily (add K a) := by
  obtain ⟨l,mem⟩ := kf
  refine ⟨a::l,?_⟩
  intro d hd
  rcases hd with kd | rfl
  · exact List.mem_cons.mpr (Or.inr (mem kd))
  · exact List.mem_cons.mpr (Or.inl rfl)

theorem contains.fit (u : contains K H) (h : fits H F) : fits K F := by
  intro s hs
  obtain ⟨g,b,hg,hb,bg,e⟩ := h hs
  exact ⟨g,b,u hg,u hb,bg,e⟩

theorem contains.anchor (u : contains K H) (h : anchors H) : anchors K :=
  ⟨u h.1,u h.2.1,fun x => u (h.2.2 x)⟩

/-- A trial is possible if its initial requirements have a closed laminar extension. -/
def possible (H F : Family α) (c : Cluster α) : Prop :=
  ∃ U, valid U F ∧ contains U H ∧ U c

theorem pair_nested (hl : laminar H) (kl : laminar K)
    (kc : K c) (small : ∀ ⦃d⦄, K d → strict d c → H d)
    (ma : maximalWithin H c a) (mb : maximalWithin H c b) :
    ∀ ⦃d⦄, K d → nested (joinC a b) d := by
  classical
  have jc : sub (joinC a b) c := fun i hi => hi.elim (ma.2.1 i) (mb.2.1 i)
  intro d kd
  by_cases cd : sub c d
  · exact Or.inl (jc.trans cd)
  rcases kl kc kd with u | dc | dis
  · exact False.elim (cd u)
  · have hd := small kd ⟨dc,cd⟩
    rcases maximal_split hl ma hd dc with da | ad
    · exact Or.inr (Or.inl (fun i hi => Or.inl (da i hi)))
    rcases maximal_split hl mb hd dc with db | bd
    · exact Or.inr (Or.inl (fun i hi => Or.inr (db i hi)))
    · exact Or.inr (Or.inr (fun i hi di =>
        hi.elim (fun ai => ad i ai di) (fun bi => bd i bi di)))
  · exact Or.inr (Or.inr (fun i hi di => dis i (jc i hi) di))

theorem pick_two (hf : finiteFamily H) (ha : anchors H) (hl : laminar H)
    (miss : ¬ H c) :
    ∃ a b, maximalWithin H c a ∧ maximalWithin H c b ∧
      apart a b ∧ ¬ H (joinC a b) := by
  classical
  have nonempty : ∃ x, c x := by
    apply Classical.byContradiction
    intro e
    have ce : c = emptyC := sub_equal
      (fun i hi => False.elim (e ⟨i,hi⟩)) (fun _ h => False.elim h)
    exact miss (ce.symm ▸ ha.2.1)
  obtain ⟨x,cx⟩ := nonempty
  obtain ⟨a,ma,_⟩ := choose_part hf ha cx
  have outside : ∃ y, c y ∧ ¬ a y := by
    apply Classical.byContradiction
    intro no
    have ca : sub c a := fun i ci =>
      Classical.byContradiction (fun ni => no ⟨i,ci,ni⟩)
    have ac := sub_equal ma.2.1 ca
    exact miss (ac ▸ ma.1)
  obtain ⟨y,cy,ny⟩ := outside
  obtain ⟨b,mb,by'⟩ := choose_part hf ha cy
  rcases maximal_split hl ma mb.1 mb.2.1 with ba | dis
  · exact False.elim (ny (ba y by'))
  refine ⟨a,b,ma,mb,dis,?_⟩
  intro h
  have jc : sub (joinC a b) c := fun i hi => hi.elim (ma.2.1 i) (mb.2.1 i)
  have ja := ma.2.2 h jc (fun _ ai => Or.inl ai)
  exact ny (ja y (Or.inr by'))

/-- Scan all disjoint pairs whose union is new. If H does not yet display F,
at least one trial must succeed on a feasible input. No binary-tree hypothesis. -/
theorem progress (hv : valid H F) (yes : feasible F) (need : ¬ fits H F) :
    ∃ a b, H a ∧ H b ∧ apart a b ∧ ¬ H (joinC a b) ∧
      possible H F (joinC a b) := by
  classical
  obtain ⟨K,kf,kl,kh,fit⟩ := supported hv yes
  have extra : ∃ d, K d ∧ ¬ H d := by
    apply Classical.byContradiction
    intro no
    have incl : contains H K :=
      fun d kd => Classical.byContradiction (fun nd => no ⟨d,kd,nd⟩)
    exact need (incl.fit fit)
  obtain ⟨d,kd,nd⟩ := extra
  obtain ⟨c,kc,nc,small⟩ := below_missing kf kd nd
  obtain ⟨a,b,ma,mb,dis,new⟩ := pick_two hv.1 hv.2.2.1 hv.2.1 nc
  have al := add_laminar kl (pair_nested hv.2.1 kl kc small ma mb)
  have incl : contains (add K (joinC a b)) K := fun _ u => Or.inl u
  have inclH : contains (add K (joinC a b)) H := fun _ u => incl (kh u)
  have av : valid (add K (joinC a b)) F :=
    ⟨add_finite kf _,al,inclH.anchor hv.2.2.1,closed_of_fits al (incl.fit fit)⟩
  exact ⟨a,b,ma.1,mb.1,dis,new,_,av,inclH,Or.inr rfl⟩

end DolloClosure

namespace DolloClosure
variable {α : Type} {F H K U : Family α} {a b c s : Cluster α}

theorem contains.trans (uk : contains U K) (kh : contains K H) : contains U H :=
  fun _ h => uk (kh h)

theorem contains.refl (H : Family α) : contains H H := fun _ h => h

theorem sub_laminar (kh : contains K H) (kl : laminar K) : laminar H :=
  fun _ _ ha hb => kl (kh ha) (kh hb)

theorem add_contains (H : Family α) (c : Cluster α) : contains (add H c) H :=
  fun _ h => Or.inl h

theorem contains_add (kh : contains K H) (kc : K c) : contains K (add H c) := by
  intro a ha
  rcases ha with h | rfl
  · exact kh h
  · exact kc

def forceBoth (H : Family α) (c s : Cluster α) : Family α :=
  add (add H (joinC c s)) (minus c s)

/-- A finite record of a closure trial. One may choose any missing consequence. -/
inductive Trial (F : Family α) : Family α → Option (Family α) → Prop where
  | reject {H : Family α} : (¬ laminar H) → Trial F H none
  | accept {H : Family α} : laminar H → closed H F → Trial F H (some H)
  | force {H : Family α} {c s : Cluster α} {out : Option (Family α)} :
      H c → F s → crosses c s →
      (¬ (H (joinC c s) ∧ H (minus c s))) →
      Trial F (forceBoth H c s) out → Trial F H out

def trialSpec (F H : Family α) : Option (Family α) → Prop
  | none => ∀ ⦃U⦄, laminar U → closed U F → contains U H → False
  | some K => laminar K ∧ closed K F ∧ contains K H ∧ (finiteFamily H → finiteFamily K)

theorem trial_correct {out : Option (Family α)} (t : Trial F H out) :
    trialSpec F H out := by
  induction t with
  | reject no =>
    exact fun _ ul _ uh => no (sub_laminar uh ul)
  | @accept H hl cl => exact ⟨hl,cl,contains.refl H,fun g => g⟩
  | @force H c s out hc fs cr _ _ ih =>
    cases out with
    | none =>
      intro U ul cl uh
      have pair := cl (uh hc) fs cr
      exact ih ul cl (contains_add (contains_add uh pair.1) pair.2)
    | some K =>
      have kh : contains (forceBoth H c s) H :=
        (add_contains _ _).trans (add_contains _ _)
      exact ⟨ih.1,ih.2.1,ih.2.2.1.trans kh,fun hf =>
        ih.2.2.2 (add_finite (add_finite hf _) _)⟩

theorem reject_impossible (t : Trial F (add H c) none) (p : possible H F c) : False := by
  obtain ⟨U,uv,uh,uc⟩ := p
  exact trial_correct t uv.2.1 uv.2.2.2 (contains_add uh uc)

theorem step_valid (hv : valid H F) (t : Trial F (add H c) (some K)) :
    valid K F ∧ contains K H ∧ K c := by
  obtain ⟨kl,kc,ka,kf⟩ := trial_correct t
  have kh := ka.trans (add_contains H c)
  exact ⟨⟨kf (add_finite hv.1 c),kl,kh.anchor hv.2.2.1,kc⟩,kh,ka (Or.inr rfl)⟩

def pair (H : Family α) (a b : Cluster α) : Prop :=
  H a ∧ H b ∧ apart a b ∧ ¬ H (joinC a b)

/-- Scan disjoint clade pairs with new union. Stop early if the current
hierarchy already displays all columns. Only a successful trial is committed. -/
inductive Run (F : Family α) : Family α → Bool → Prop where
  | done {H : Family α} : fits H F → Run F H true
  | blocked {H : Family α} : (¬ fits H F) →
      (∀ a b, pair H a b → Trial F (add H (joinC a b)) none) → Run F H false
  | commit {H K : Family α} {a b : Cluster α} {v : Bool} :
      pair H a b → Trial F (add H (joinC a b)) (some K) → Run F K v → Run F H v

/-- For every finite run, the decision is correct and independent of trial order. -/
theorem run_correct {v : Bool} (r : Run F H v) (hv : valid H F) :
    v = true ↔ feasible F := by
  induction r with
  | @done H fit => exact ⟨fun _ => ⟨H,hv.1,hv.2.1,hv.2.2.1,fit⟩,fun _ => rfl⟩
  | blocked need no =>
    constructor
    · intro e
      cases e
    · intro yes
      obtain ⟨a,b,ha,hb,dis,new,p⟩ := progress hv yes need
      exact False.elim (reject_impossible (no a b ⟨ha,hb,dis,new⟩) p)
  | commit _ t _ ih => exact ih (step_valid hv t).1

end DolloClosure

-- Bounds

/- A polynomial bound on the number of successful additions. Every nonempty
clade is the least containing clade of two of its leaves, allowing repeats. -/
namespace DolloClosure
open Classical
variable {α : Type} {H K F : Family α} {a b c : Cluster α}

def key (H : Family α) (c : Cluster α) : Option (α × α) → Prop
  | none => c = emptyC
  | some (x,y) => c x ∧ c y ∧ ∀ ⦃d⦄, H d → d x → d y → sub c d

theorem unique_key {p : Option (α × α)}
    (ha : H a) (hb : H b) (ka : key H a p) (kb : key H b p) : a=b := by
  cases p with
  | none => exact Eq.trans ka (Eq.symm kb)
  | some p =>
    rcases p with ⟨x,y⟩
    exact sub_equal (ka.2.2 hb kb.1 kb.2.1) (kb.2.2 ha ka.1 ka.2.1)

theorem pair_key (hf : finiteFamily H) (hl : laminar H) (hc : H c) :
    ∃ p, key H c p := by
  by_cases ex : ∃ x, c x
  · obtain ⟨x,cx⟩ := ex
    by_cases lower : ∃ d, H d ∧ strict d c ∧ d x
    · obtain ⟨d,hd,dc,dx⟩ := lower
      obtain ⟨l,mem⟩ := hf
      obtain ⟨e,⟨he,ec,ex'⟩,_,maxe⟩ :=
        minimal_aux (fun (a b : Cluster α) => strict b a)
          (fun _ _ _ u v => strict.trans v u) strict_irrefl
          (fun z => H z ∧ strict z c ∧ z x) l (x := d) ⟨hd,dc,dx⟩
      have outside : ∃ y, c y ∧ ¬e y :=
        Classical.byContradiction (fun no => ec.2
          (fun y cy => Classical.byContradiction (fun ny => no ⟨y,cy,ny⟩)))
      obtain ⟨y,cy,ny⟩ := outside
      refine ⟨some (x,y),cx,cy,?_⟩
      intro u hu ux uy
      by_cases cu : sub c u
      · exact cu
      have uc : strict u c := by
        rcases hl hc hu with q | q | q
        · exact False.elim (cu q)
        · exact ⟨q,cu⟩
        · exact False.elim (q x cx ux)
      have ue : ¬ sub u e := fun q => ny (q y uy)
      rcases hl he hu with q | q | q
      · exact False.elim (maxe u (mem hu) ⟨hu,uc,ux⟩ ⟨q,ue⟩)
      · exact False.elim (ue q)
      · exact False.elim (q x ex' ux)
    · refine ⟨some (x,x),cx,cx,?_⟩
      intro d hd dx _
      by_cases cd : sub c d
      · exact cd
      rcases hl hc hd with q | q | q
      · exact q
      · exact False.elim (lower ⟨d,hd,⟨q,cd⟩,dx⟩)
      · exact False.elim (q x cx dx)
  · exact ⟨none,sub_equal (fun x hx => False.elim (ex ⟨x,hx⟩)) (fun _ h => False.elim h)⟩

variable [Fintype α]

noncomputable def count (H : Family α) : Nat := Fintype.card {c // H c}

theorem finite_all (H : Family α) : finiteFamily H := by
  refine ⟨(Finset.univ : Finset (Cluster α)).toList,?_⟩
  intro c _
  exact Finset.mem_toList.mpr (Finset.mem_univ c)

theorem count_le (hl : laminar H) :
    count H ≤ Fintype.card α * Fintype.card α + 1 := by
  let f : {c // H c} → Option (α × α) :=
    fun d => Classical.choose (pair_key (finite_all H) hl d.property)
  have inj : Function.Injective f := by
    intro a b e
    have ka : key H a.val (f a) :=
      Classical.choose_spec (pair_key (finite_all H) hl a.property)
    have kb : key H b.val (f b) :=
      Classical.choose_spec (pair_key (finite_all H) hl b.property)
    rw [e] at ka
    exact Subtype.ext (unique_key a.property b.property ka kb)
  have h := Fintype.card_le_of_injective f inj
  rw [Fintype.card_option,Fintype.card_prod] at h
  exact h

theorem count_lt (kh : contains K H) (kc : K c) (nc : ¬ H c) :
    count H < count K := by
  let f : {d // H d} → {d // K d} := fun d => ⟨d.val,kh d.property⟩
  apply Fintype.card_lt_of_injective_not_surjective f
  · exact fun a b h => Subtype.ext (congrArg (fun z : {d // K d} => z.val) h)
  · intro surj
    obtain ⟨d,e⟩ := surj ⟨c,kc⟩
    have dc : d.val = c := congrArg (fun z : {d // K d} => z.val) e
    exact nc (dc ▸ d.property)

theorem force_increases (h : ¬ (H (joinC c a) ∧ H (minus c a))) :
    count H < count (forceBoth H c a) := by
  have incl : contains (forceBoth H c a) H :=
    (add_contains _ _).trans (add_contains _ _)
  by_cases u : H (joinC c a)
  · exact count_lt incl (c := minus c a) (Or.inr rfl) (fun v => h ⟨u,v⟩)
  · exact count_lt incl (c := joinC c a) (Or.inl (Or.inr rfl)) u

end DolloClosure

namespace DolloClosure
open Classical
variable {α : Type} [Fintype α] {F H K : Family α}

def cap (α : Type) [Fintype α] : Nat := Fintype.card α * Fintype.card α + 1

/-- Even a choice of consequences made without a display always reaches a result. -/
theorem trial_exists (F : Family α) (fuel : Nat) (enough : cap α < fuel + count H) :
    ∃ o, Trial F H o := by
  induction fuel generalizing H with
  | zero =>
    exact ⟨none,Trial.reject (fun hl =>
      (Nat.not_lt_of_ge (show count H ≤ cap α from count_le hl))
        (by simpa only [Nat.zero_add] using enough))⟩
  | succ fuel ih =>
    by_cases hl : laminar H
    · by_cases cl : closed H F
      · exact ⟨some H,Trial.accept hl cl⟩
      · have missing : ∃ c s, H c ∧ F s ∧ crosses c s ∧
            ¬ (H (joinC c s) ∧ H (minus c s)) := by
          apply Classical.byContradiction
          intro no
          exact cl (fun c s hc fs cr => Classical.byContradiction
            (fun neg => no ⟨c,s,hc,fs,cr,neg⟩))
        obtain ⟨c,s,hc,fs,cr,neg⟩ := missing
        have step := force_increases neg
        obtain ⟨o,t⟩ := ih (H := forceBoth H c s) (by omega)
        exact ⟨o,Trial.force hc fs cr neg t⟩
    · exact ⟨none,Trial.reject hl⟩

theorem trial_total (F H : Family α) : ∃ o, Trial F H o :=
  trial_exists F (cap α + 1) (by omega)

theorem run_exists (hv : valid H F) (fuel : Nat) (enough : cap α < fuel + count H) :
    ∃ v, Run F H v := by
  induction fuel generalizing H with
  | zero =>
    have x : count H ≤ cap α := count_le hv.2.1
    omega
  | succ fuel ih =>
    by_cases fit : fits H F
    · exact ⟨true,Run.done fit⟩
    by_cases success : ∃ a b K, pair H a b ∧ Trial F (add H (joinC a b)) (some K)
    · obtain ⟨a,b,K,ab,t⟩ := success
      obtain ⟨kv,kh,ku⟩ := step_valid hv t
      have step := count_lt kh ku ab.2.2.2
      obtain ⟨v,r⟩ := ih kv (by omega)
      exact ⟨v,Run.commit ab t r⟩
    · refine ⟨false,Run.blocked fit ?_⟩
      intro a b ab
      obtain ⟨o,t⟩ := trial_total F (add H (joinC a b))
      cases o with
      | none => exact t
      | some K => exact False.elim (success ⟨a,b,K,ab,t⟩)

def base (α : Type) : Family α :=
  fun a => a = fullC ∨ a = emptyC ∨ ∃ x, a = singletonC x

theorem base_valid (F : Family α) : valid (base α) F := by
  have no : ∀ ⦃c s : Cluster α⦄, base α c → ¬ crosses c s := by
    intro c s hc h
    obtain ⟨⟨x,cx,sx⟩,⟨y,cy,ny⟩,⟨z,_,nz⟩⟩ := h
    rcases hc with rfl | rfl | ⟨i,rfl⟩
    · exact nz True.intro
    · exact cx
    · have xy : x=y := Eq.trans cx (Eq.symm cy)
      exact ny (xy ▸ sx)
  exact ⟨finite_all _,fun _ _ h _ => noncross (no h),
    ⟨Or.inl rfl,Or.inr (Or.inl rfl),fun x => Or.inr (Or.inr ⟨x,rfl⟩)⟩,
    fun _ _ h _ cr => False.elim (no h cr)⟩

theorem total_correct (F : Family α) :
    ∃ v, Run F (base α) v ∧ (v = true ↔ feasible F) := by
  obtain ⟨v,r⟩ := run_exists (base_valid F) (cap α + 1) (by omega)
  exact ⟨v,r,run_correct r (base_valid F)⟩

end DolloClosure

-- Decide

/- Executable refinement of the abstract run semantics. Input and intermediate
families are lists of finite sets. The implementation never enumerates a power set. -/
namespace DolloClosure

variable {α β γ : Type}

def scan (f : β → Option γ) : List β → Option γ
  | [] => none
  | x :: xs => match f x with
    | some y => some y
    | none => scan f xs

theorem scan_some {f : β → Option γ} {l : List β} {y : γ}
    (e : scan f l = some y) : ∃ x ∈ l, f x = some y := by
  induction l with
  | nil => cases e
  | cons x l ih =>
    cases q : f x with
    | none =>
      obtain ⟨z,hz,fz⟩ := ih (by simpa [scan,q] using e)
      exact ⟨z,List.mem_cons.mpr (Or.inr hz),fz⟩
    | some z =>
      exact ⟨x,List.mem_cons.mpr (Or.inl rfl),by simpa [scan,q] using e⟩

theorem scan_none {f : β → Option γ} {l : List β}
    (e : scan f l = none) : ∀ x ∈ l, f x = none := by
  induction l with
  | nil => intro x hx; cases hx
  | cons a l ih =>
    cases q : f a with
    | some z => simp [scan,q] at e
    | none =>
      intro x hx
      rcases List.mem_cons.mp hx with rfl | h
      · exact q
      · exact ih (by simpa [scan,q] using e) x h

abbrev Sets (α : Type) := List (Finset α)

def clade (u : Finset α) : Cluster α := fun x => x ∈ u

def denote (l : Sets α) : Family α := fun a => ∃ u ∈ l, a = clade u

variable {u v : Finset α} {l : Sets α}

theorem clade_inj (eq : clade u = clade v) : u=v := by
  ext x
  exact Iff.of_eq (congrFun eq x)

@[simp] theorem denote_mem : denote l (clade u) ↔ u ∈ l := by
  constructor
  · rintro ⟨v,hv,e⟩
    exact (clade_inj e).symm ▸ hv
  · exact fun h => ⟨u,h,rfl⟩

theorem denote_cons (u : Finset α) (l : Sets α) :
    denote (u::l) = add (denote l) (clade u) := by
  funext a
  apply propext
  constructor
  · rintro ⟨v,hv,e⟩
    rcases List.mem_cons.mp hv with rfl | m
    · exact Or.inr e
    · exact Or.inl ⟨v,m,e⟩
  · rintro (⟨v,m,e⟩|e)
    · exact ⟨v,List.mem_cons.mpr (Or.inr m),e⟩
    · exact ⟨u,List.mem_cons.mpr (Or.inl rfl),e⟩

variable [DecidableEq α]

@[simp] theorem clade_union (u v : Finset α) :
    clade (u ∪ v) = joinC (clade u) (clade v) :=
  funext (fun _ => propext Finset.mem_union)

@[simp] theorem clade_diff (u v : Finset α) :
    clade (u \ v) = minus (clade u) (clade v) :=
  funext (fun _ => propext Finset.mem_sdiff)

def nestTest (u v : Finset α) : Bool :=
  decide (u ⊆ v ∨ v ⊆ u ∨ Disjoint u v)

theorem nest_iff (u v : Finset α) :
    nestTest u v = true ↔ nested (clade u) (clade v) := by
  unfold nestTest
  rw [decide_eq_true_eq]
  constructor
  · rintro (a|b|c)
    · exact Or.inl (fun _ h => a h)
    · exact Or.inr (Or.inl (fun _ h => b h))
    · exact Or.inr (Or.inr (fun _ h k => Finset.disjoint_left.mp c h k))
  · rintro (a|b|c)
    · exact Or.inl (fun _ h => a _ h)
    · exact Or.inr (Or.inl (fun _ h => b _ h))
    · exact Or.inr (Or.inr (Finset.disjoint_left.mpr (fun _ h k => c _ h k)))

def lamTest (l : Sets α) : Bool := l.all (fun a => l.all (nestTest a))

theorem lam_iff (l : Sets α) : lamTest l = true ↔ laminar (denote l) := by
  simp only [lamTest,List.all_eq_true,nest_iff]
  constructor
  · rintro f _ _ ⟨u,hu,rfl⟩ ⟨v,hv,rfl⟩
    exact f u hu v hv
  · exact fun f _ hu _ hv => f (denote_mem.mpr hu) (denote_mem.mpr hv)

def fitsTest (l cols : Sets α) : Bool :=
  cols.all (fun s => l.any (fun g => l.any (fun b => decide (b ⊆ g ∧ s = g \ b))))

theorem fits_iff (l cols : Sets α) :
    fitsTest l cols = true ↔ fits (denote l) (denote cols) := by
  simp only [fitsTest,List.all_eq_true,List.any_eq_true,decide_eq_true_eq]
  constructor
  · rintro f _ ⟨s,hs,rfl⟩
    obtain ⟨g,hg,b,hb,bg,e⟩ := f s hs
    exact ⟨_,_,denote_mem.mpr hg,denote_mem.mpr hb,fun _ h => bg h,by rw [e,clade_diff]⟩
  · intro f s hs
    obtain ⟨_,_,⟨g,hg,rfl⟩,⟨b,hb,rfl⟩,bg,e⟩ := f (denote_mem.mpr hs)
    exact ⟨g,hg,b,hb,fun _ h => bg _ h,clade_inj (by rw [clade_diff]; exact e)⟩

end DolloClosure

namespace DolloClosure
variable {α : Type}
def pairs (l r : Sets α) : List (Finset α × Finset α) :=
  l.flatMap (fun a => r.map (fun b => (a,b)))

theorem pair_mem {l r : Sets α} {a b : Finset α} :
    (a,b) ∈ pairs l r ↔ a ∈ l ∧ b ∈ r := by
  simp [pairs]

theorem cross_not_nested {c s : Cluster α} (h : crosses c s) : ¬ nested c s := by
  obtain ⟨⟨x,cx,sx⟩,⟨y,cy,ny⟩,⟨z,sz,nz⟩⟩ := h
  rintro (cs|sc|d)
  · exact ny (cs y cy)
  · exact nz (sc z sz)
  · exact d x cx sx

variable [DecidableEq α]
def demand (l : Sets α) (p : Finset α × Finset α) : Option (Finset α × Finset α) :=
  if nestTest p.1 p.2 then none
  else if p.1 ∪ p.2 ∈ l ∧ p.1 \ p.2 ∈ l then none
  else some p

def missing (l cols : Sets α) : Option (Finset α × Finset α) :=
  scan (demand l) (pairs l cols)

theorem missing_none {l cols : Sets α} (e : missing l cols = none) :
    closed (denote l) (denote cols) := by
  rintro _ _ ⟨c,hc,rfl⟩ ⟨s,hs,rfl⟩ x
  have h := scan_none e (c,s) (pair_mem.mpr ⟨hc,hs⟩)
  have n : ¬ nestTest c s = true :=
    fun a => cross_not_nested x ((nest_iff c s).mp a)
  have both : c ∪ s ∈ l ∧ c \ s ∈ l := by
    by_contra k
    simp [demand,n,k] at h
  rw [← clade_union,← clade_diff]
  exact ⟨denote_mem.mpr both.1,denote_mem.mpr both.2⟩

theorem missing_some {l cols : Sets α} {c s : Finset α}
    (e : missing l cols = some (c,s)) :
    denote l (clade c) ∧ denote cols (clade s) ∧ crosses (clade c) (clade s) ∧
    ¬ (denote l (joinC (clade c) (clade s)) ∧ denote l (minus (clade c) (clade s))) := by
  obtain ⟨⟨u,v⟩,mem,r⟩ := scan_some e
  have m := pair_mem.mp mem
  by_cases n : nestTest u v = true
  · simp [demand,n] at r
  by_cases k : u ∪ v ∈ l ∧ u \ v ∈ l
  · simp [demand,n,k] at r
  have eq : (u,v) = (c,s) := Option.some.inj (by simpa [demand,n,k] using r)
  cases eq
  refine ⟨denote_mem.mpr m.1,denote_mem.mpr m.2,?_,?_⟩
  · exact Classical.byContradiction (fun q => n ((nest_iff _ _).mpr (noncross q)))
  · rw [← clade_union,← clade_diff,denote_mem,denote_mem]
    exact k

def closeLoop (cols : Sets α) : Nat → Sets α → Option (Sets α)
  | 0, _ => none
  | fuel+1, l =>
    if lamTest l then
      match missing l cols with
      | none => some l
      | some (c,s) => closeLoop cols fuel ((c \ s) :: (c ∪ s) :: l)
    else none

theorem denote_force (l : Sets α) (c s : Finset α) :
    denote ((c \ s) :: (c ∪ s) :: l) = forceBoth (denote l) (clade c) (clade s) := by
  rw [denote_cons,denote_cons,clade_union,clade_diff]
  rfl

variable [Fintype α]
theorem close_loop_correct (cols : Sets α) {l : Sets α} (fuel : Nat)
    (enough : cap α < fuel + count (denote l)) :
    Trial (denote cols) (denote l) ((closeLoop cols fuel l).map denote) := by
  induction fuel generalizing l with
  | zero =>
    apply Trial.reject
    intro hl
    have le : count (denote l) ≤ cap α := count_le hl
    omega
  | succ fuel ih =>
    by_cases hl : lamTest l = true
    · cases q : missing l cols with
      | none =>
        simp only [closeLoop,hl,if_true,q,Option.map_some]
        exact Trial.accept ((lam_iff l).mp hl) (missing_none q)
      | some p =>
        rcases p with ⟨c,s⟩
        obtain ⟨hc,hs,x,neg⟩ := missing_some q
        have step := force_increases neg
        have ih' := ih (l := (c \ s) :: (c ∪ s) :: l) (by rw [denote_force]; omega)
        rw [denote_force] at ih'
        simp only [closeLoop,hl,if_true,q]
        exact Trial.force hc hs x neg ih'
    · simp only [closeLoop,if_neg hl,Option.map_none]
      exact Trial.reject (fun h => hl ((lam_iff l).mpr h))

def closeTest (cols l : Sets α) : Option (Sets α) :=
  closeLoop cols (cap α + 1) l

theorem close_correct (cols l : Sets α) :
    Trial (denote cols) (denote l) ((closeTest cols l).map denote) :=
  close_loop_correct cols (cap α + 1) (by omega)
end DolloClosure

namespace DolloClosure
variable {α : Type} [DecidableEq α] [Fintype α]

def testPair (cols l : Sets α) (p : Finset α × Finset α) : Option (Sets α) :=
  if Disjoint p.1 p.2 ∧ p.1 ∪ p.2 ∉ l then
    closeTest cols ((p.1 ∪ p.2) :: l)
  else none

def tryPairs (cols l : Sets α) : Option (Sets α) :=
  scan (testPair cols l) (pairs l l)

theorem pairs_none {l cols : Sets α} (e : tryPairs cols l = none) :
    ∀ a b, pair (denote l) a b →
      Trial (denote cols) (add (denote l) (joinC a b)) none := by
  rintro _ _ ⟨⟨a,ha,rfl⟩,⟨b,hb,rfl⟩,dis,n⟩
  have d : Disjoint a b := Finset.disjoint_left.mpr (fun _ h k => dis _ h k)
  have fresh : a ∪ b ∉ l := fun m => n (by rw [← clade_union]; exact denote_mem.mpr m)
  have t := scan_none e (a,b) (pair_mem.mpr ⟨ha,hb⟩)
  have fail : closeTest cols ((a ∪ b) :: l) = none := by
    simpa [testPair,d,fresh] using t
  have r := close_correct cols ((a ∪ b) :: l)
  rw [fail,denote_cons,clade_union] at r
  exact r

theorem pairs_some {l cols k : Sets α} (e : tryPairs cols l = some k) :
    ∃ a b, pair (denote l) a b ∧
      Trial (denote cols) (add (denote l) (joinC a b)) (some (denote k)) := by
  obtain ⟨⟨a,b⟩,mem,t⟩ := scan_some e
  have m := pair_mem.mp mem
  have good : Disjoint a b ∧ a ∪ b ∉ l := by
    by_contra no
    simp only [testPair,if_neg no] at t
    cases t
  have ok : closeTest cols ((a ∪ b) :: l) = some k := by
    simpa only [testPair,if_pos good] using t
  have r := close_correct cols ((a ∪ b) :: l)
  rw [ok,denote_cons,clade_union] at r
  refine ⟨clade a,clade b,⟨denote_mem.mpr m.1,denote_mem.mpr m.2,?_,?_⟩,r⟩
  · exact fun _ h k => Finset.disjoint_left.mp good.1 h k
  · rw [← clade_union,denote_mem]
    exact good.2

def solveLoop (cols : Sets α) : Nat → Sets α → Bool
  | 0, _ => false
  | fuel+1, l =>
    if fitsTest l cols then true
    else match tryPairs cols l with
         | none => false
         | some k => solveLoop cols fuel k

theorem solve_loop_correct (cols : Sets α) {l : Sets α} (fuel : Nat)
    (validL : valid (denote l) (denote cols)) (enough : cap α < fuel + count (denote l)) :
    Run (denote cols) (denote l) (solveLoop cols fuel l) := by
  induction fuel generalizing l with
  | zero =>
    have le : count (denote l) ≤ cap α := count_le validL.2.1
    omega
  | succ fuel ih =>
    by_cases fit : fitsTest l cols = true
    · simp only [solveLoop,if_pos fit]
      exact Run.done ((fits_iff _ _).mp fit)
    cases q : tryPairs cols l with
    | none =>
      simp only [solveLoop,if_neg fit,q]
      exact Run.blocked (fun h => fit ((fits_iff _ _).mpr h)) (pairs_none q)
    | some k =>
      simp only [solveLoop,if_neg fit,q]
      obtain ⟨a,b,ab,t⟩ := pairs_some q
      obtain ⟨kv,kh,ku⟩ := step_valid validL t
      have step := count_lt kh ku ab.2.2.2
      exact Run.commit ab t (ih kv (by omega))

def start (xs : List α) : Sets α :=
  Finset.univ :: ∅ :: xs.map (fun x => {x})

omit [DecidableEq α] in
theorem start_denotes {xs : List α} (all : ∀ x, x ∈ xs) :
    denote (start xs) = base α := by
  have top : clade (Finset.univ : Finset α) = fullC := by
    funext x
    exact propext ⟨fun _ => True.intro,fun _ => Finset.mem_univ x⟩
  have bot : clade (∅ : Finset α) = emptyC := by
    funext x
    exact propext ⟨fun h => (Finset.notMem_empty x) h,fun h => False.elim h⟩
  have one (i : α) : clade ({i} : Finset α) = singletonC i :=
    funext (fun _ => propext Finset.mem_singleton)
  funext c
  apply propext
  constructor
  · rintro ⟨v,h,rfl⟩
    simp only [start,List.mem_cons,List.mem_map] at h
    rcases h with rfl | rfl | ⟨i,_,rfl⟩
    · exact Or.inl top
    · exact Or.inr (Or.inl bot)
    · exact Or.inr (Or.inr ⟨i,one i⟩)
  · rintro (rfl | rfl | ⟨i,rfl⟩)
    · exact ⟨_,List.mem_cons.mpr (Or.inl rfl),top.symm⟩
    · exact ⟨_,List.mem_cons.mpr (Or.inr (List.mem_cons.mpr (Or.inl rfl))),bot.symm⟩
    · exact ⟨{i},by simp [start,all i],(one i).symm⟩

def recognize {n : Nat} (cols : Sets (Fin n)) : Bool :=
  solveLoop cols (cap (Fin n) + 1) (start (List.finRange n))

theorem recognize_correct {n : Nat} (cols : Sets (Fin n)) :
    recognize cols = true ↔ feasible (denote cols) := by
  have st := start_denotes (xs := List.finRange n) (fun x => by simp)
  have v : valid (denote (start (List.finRange n))) (denote cols) := by
    rw [st]
    exact base_valid _
  exact run_correct (solve_loop_correct cols (cap (Fin n) + 1) v (by omega)) v
end DolloClosure

-- Model

/- Model definitions from @mt211211's proposed biology statement, PR 69
   d1bfe86beef58c972a9e8490ac538395d078f9d8. Local comparison only.
   No statement or placeholder theorem is imported. -/
namespace Bio.Dollo1

/-- `v` has no child: it is a leaf of the tree given by `parent` (rooted at `0`). -/
def IsLeaf {N : ℕ} (parent : Fin (N + 1) → Fin (N + 1)) (v : Fin (N + 1)) : Prop :=
  ∀ w, w ≠ 0 → parent w ≠ v

/-- A 1-Dollo (persistent perfect) phylogeny for the binary matrix with rows `rows`, each of length `n`:
a tree rooted at `0` given by parent pointers on `Fin (N + 1)`, with a binary state on each vertex, the root
all zeros, each character gained (`false → true`) on exactly one edge and lost (`true → false`) on at most one
edge, and whose leaves are exactly the rows. -/
def IsPhylogeny (n : ℕ) (rows : List (List Bool)) {N : ℕ} (parent : Fin (N + 1) → Fin (N + 1))
    (label : Fin (N + 1) → Fin n → Bool) : Prop :=
  (∀ v : Fin (N + 1), v ≠ 0 → parent v < v) ∧
  (∀ c, label 0 c = false) ∧
  (∀ c, ∃! v : Fin (N + 1), v ≠ 0 ∧ label (parent v) c = false ∧ label v c = true) ∧
  (∀ c, ∀ v w : Fin (N + 1), v ≠ 0 → w ≠ 0 →
    label (parent v) c = true → label v c = false →
    label (parent w) c = true → label w c = false → v = w) ∧
  (∀ r ∈ rows, ∃ v, IsLeaf parent v ∧ List.ofFn (label v) = r) ∧
  (∀ v, IsLeaf parent v → List.ofFn (label v) ∈ rows)

/-- The 1-Dollo phylogeny problem: the rows all have the same length `n`, and some 1-Dollo phylogeny has
exactly these rows as leaves. -/
def OneDollo (rows : List (List Bool)) : Prop :=
  ∃ n : ℕ, (∀ r ∈ rows, r.length = n) ∧
    ∃ (N : ℕ) (parent : Fin (N + 1) → Fin (N + 1)) (label : Fin (N + 1) → Fin n → Bool),
      IsPhylogeny n rows parent label

end Bio.Dollo1

-- FromTree

namespace DolloClosure
open Bio.Dollo1

abbrev Vertex (N : Nat) := Fin (N+1)
variable {N n : Nat} {p : Vertex N → Vertex N}
variable {f : Vertex N → Fin n → Bool} {r : List (List Bool)}

/-- Reflexive ancestry. The parent slot of the root is ignored. -/
inductive Anc (p : Vertex N → Vertex N) (a : Vertex N) : Vertex N → Prop where
  | here : Anc p a a
  | down {v : Vertex N} : v ≠ 0 → Anc p a (p v) → Anc p a v

variable {x y z : Vertex N}
theorem Anc.trans (xy : Anc p x y) (yz : Anc p y z) : Anc p x z := by
  induction yz with
  | here => exact xy
  | down nz _ ih => exact .down nz ih

theorem Anc.le (hp : ∀ v, v ≠ 0 → p v < v) (h : Anc p x y) : x ≤ y := by
  induction h with
  | here => exact le_rfl
  | @down v nz _ ih => exact le_trans ih (le_of_lt (hp v nz))

theorem Anc.chain (xz : Anc p x z) (yz : Anc p y z) : Anc p x y ∨ Anc p y x := by
  induction xz with
  | here => exact Or.inr yz
  | @down v nz xp ih =>
    cases yz with
    | here => exact Or.inl (.down nz xp)
    | down _ yp => exact ih yp

def gain (p : Vertex N → Vertex N) (f : Vertex N → Fin n → Bool)
    (j : Fin n) (v : Vertex N) : Prop :=
  v ≠ 0 ∧ f (p v) j = false ∧ f v j = true
def loss (p : Vertex N → Vertex N) (f : Vertex N → Fin n → Bool)
    (j : Fin n) (v : Vertex N) : Prop :=
  v ≠ 0 ∧ f (p v) j = true ∧ f v j = false

theorem from_gain (h : IsPhylogeny n r p f) {j : Fin n} {g v : Vertex N}
    (hg : gain p f j g) (onV : f v j = true) : Anc p g v := by
  have nz : v ≠ 0 := by
    intro eq
    rw [eq,h.2.1] at onV
    contradiction
  cases prev : f (p v) j with
  | false =>
    have eq : g = v := (h.2.2.1 j).unique hg ⟨nz,prev,onV⟩
    rw [eq]
    exact .here
  | true => exact .down nz (from_gain h hg prev)
termination_by v.val
decreasing_by exact h.1 v nz

theorem loss_below_gain (h : IsPhylogeny n r p f) {j : Fin n} {g b : Vertex N}
    (hg : gain p f j g) (hb : loss p f j b) : Anc p g b :=
  .down hb.1 (from_gain h hg hb.2.1)

theorem off_below_loss (h : IsPhylogeny n r p f) {j : Fin n} {v b : Vertex N}
    (hb : loss p f j b) (bv : Anc p b v) : f v j = false := by
  induction bv with
  | here => exact hb.2.2
  | @down w nz bw ih =>
    cases now : f w j with
    | false => rfl
    | true =>
      have gw : gain p f j w := ⟨nz,ih,now⟩
      have wb := loss_below_gain h gw hb
      have bad := le_trans (Anc.le h.1 wb) (Anc.le h.1 bw)
      exact False.elim ((not_le_of_gt (h.1 w nz)) bad)

theorem lost_if_off (_h : IsPhylogeny n r p f) {j : Fin n} {g v : Vertex N}
    (hg : gain p f j g) (gv : Anc p g v) (off : f v j = false) :
    ∃ b, loss p f j b ∧ Anc p b v := by
  induction gv with
  | here =>
    rw [hg.2.2] at off
    contradiction
  | @down w nz _ ih =>
    cases prev : f (p w) j with
    | false =>
      obtain ⟨b,hb,bp⟩ := ih prev
      exact ⟨b,hb,.down nz bp⟩
    | true => exact ⟨w,⟨nz,prev,off⟩,.here⟩

variable {α : Type}

def desc (p : Vertex N → Vertex N) (leaves : α → Vertex N) (v : Vertex N) :
    Cluster α := fun x => Anc p v (leaves x)

def treeFamily (p : Vertex N → Vertex N) (leaves : α → Vertex N) :
    Family α := fun a => base α a ∨ ∃ v, a = desc p leaves v

theorem tree_laminar [Fintype α] (l : α → Vertex N) :
    laminar (treeFamily p l) := by
  intro a b ha hb
  apply noncross
  intro cr
  rcases ha with ba | ⟨x,rfl⟩
  · obtain ⟨⟨i,ai,bi⟩,⟨j,aj,nj⟩,⟨k,bk,nk⟩⟩ := cr
    rcases ba with rfl | rfl | ⟨z,rfl⟩
    · exact nk True.intro
    · exact ai
    · have ij : i=j := Eq.trans ai (Eq.symm aj)
      exact nj (ij ▸ bi)
  rcases hb with bb | ⟨y,rfl⟩
  · obtain ⟨⟨i,ai,bi⟩,⟨j,aj,nj⟩,⟨k,bk,nk⟩⟩ := cr
    rcases bb with rfl | rfl | ⟨z,rfl⟩
    · exact nj True.intro
    · exact bi
    · have ik : i=k := Eq.trans bi (Eq.symm bk)
      exact nk (ik ▸ ai)
  obtain ⟨⟨i,xi,yi⟩,⟨j,xj,nyj⟩,⟨k,yk,nxk⟩⟩ := cr
  rcases Anc.chain xi yi with xy | yx
  · exact nxk (Anc.trans xy yk)
  · exact nyj (Anc.trans yx xj)

theorem tree_display (h : IsPhylogeny n r p f) (l : α → Vertex N) (j : Fin n) :
    displays (treeFamily p l) (fun x => f (l x) j = true) := by
  classical
  obtain ⟨g,hg,_⟩ := h.2.2.1 j
  have gg : gain p f j g := hg
  by_cases lost : ∃ b, loss p f j b
  · obtain ⟨b,hb⟩ := lost
    refine ⟨desc p l g,desc p l b,Or.inr ⟨g,rfl⟩,Or.inr ⟨b,rfl⟩,
      fun _ u => Anc.trans (loss_below_gain h gg hb) u,?_⟩
    funext i
    apply propext
    constructor
    · intro onV
      exact ⟨from_gain h gg onV,fun off =>
        Bool.noConfusion (onV.symm.trans (off_below_loss h hb off))⟩
    · intro u
      cases e : f (l i) j with
      | true => rfl
      | false =>
        obtain ⟨d,hd,dl⟩ := lost_if_off h gg u.1 e
        have bd := h.2.2.2.1 j b d hb.1 hd.1 hb.2.1 hb.2.2 hd.2.1 hd.2.2
        subst d
        exact False.elim (u.2 dl)
  · refine ⟨desc p l g,emptyC,Or.inr ⟨g,rfl⟩,Or.inl (Or.inr (Or.inl rfl)),
      fun _ u => False.elim u,?_⟩
    funext i
    apply propext
    constructor
    · exact fun onV => ⟨from_gain h gg onV,fun h => h⟩
    · intro u
      cases e : f (l i) j with
      | true => rfl
      | false =>
        obtain ⟨b,hb,_⟩ := lost_if_off h gg u.1 e
        exact False.elim (lost ⟨b,hb⟩)

end DolloClosure

namespace DolloClosure
open Bio.Dollo1
variable {N n : Nat} {p : Vertex N → Vertex N}
variable {f : Vertex N → Fin n → Bool} {r : List (List Bool)}

def column (r : List (List Bool)) {n : Nat} (j : Fin n) : Finset (Fin r.length) :=
  Finset.univ.filter (fun i => (r.get i)[j.val]? = some true)

def columns (r : List (List Bool)) (n : Nat) : Sets (Fin r.length) :=
  (List.finRange n).map (column r)

theorem column_mem (r : List (List Bool)) (j : Fin n) :
    column r j ∈ columns r n :=
  List.mem_map.mpr ⟨j,by simp,rfl⟩

theorem column_bit (r : List (List Bool)) (i : Fin r.length) (j : Fin n) :
    clade (column r j) i ↔ (r.get i)[j.val]? = some true := by
  simp [clade,column]

theorem from_tree (h : IsPhylogeny n r p f) : feasible (denote (columns r n)) := by
  classical
  have hit (i : Fin r.length) : ∃ v, List.ofFn (f v) = r.get i := by
    obtain ⟨v,_,e⟩ := h.2.2.2.2.1 (r.get i) (List.get_mem r i)
    exact ⟨v,e⟩
  let l (i : Fin r.length) := Classical.choose (hit i)
  have lab (i : Fin r.length) : List.ofFn (f (l i)) = r.get i :=
    Classical.choose_spec (hit i)
  refine ⟨treeFamily p l,finite_all _,tree_laminar l,?_,?_⟩
  · exact ⟨Or.inl (Or.inl rfl),Or.inl (Or.inr (Or.inl rfl)),
      fun i => Or.inl (Or.inr (Or.inr ⟨i,rfl⟩))⟩
  rintro _ ⟨s,hs,rfl⟩
  obtain ⟨j,_,rfl⟩ := List.mem_map.mp hs
  have eq : clade (column r j) = (fun i => f (l i) j = true) := by
    funext i
    apply propext
    rw [column_bit,← lab i]
    simp [j.isLt]
  rw [eq]
  exact tree_display h l j

theorem tree_nonempty (h : IsPhylogeny n r p f) : r ≠ [] := by
  have leaf : IsLeaf p (Fin.last N) := by
    intro w nw eq
    have e := h.1 w nw
    rw [eq] at e
    exact (not_lt_of_ge (Fin.le_last w)) e
  have m := h.2.2.2.2.2 _ leaf
  intro eq
  rw [eq] at m
  cases m

end DolloClosure

-- Numbering

namespace DolloClosure
open Bio.Dollo1
open Classical

variable {ι : Type} [Fintype ι]

/-- Give a finite ranked tree contiguous increasing vertex numbers.
The second coordinate breaks ties between vertices of equal rank. -/
theorem numbering (root : ι) (p : ι → ι) (rank : ι → Nat)
    (hp : ∀ x, x ≠ root → rank (p x) < rank x) :
    ∃ N : Nat, ∃ e : ι ≃ Vertex N, e root = 0 ∧ ∀ x, x ≠ root → e (p x) < e x := by
  let m := Fintype.card ι
  have pos : 0 < m := Fintype.card_pos_iff.mpr ⟨root⟩
  let idx := Fintype.equivFin ι
  let r (x : ι) := rank x * m + (idx x).val
  have mono {x y : ι} (h : rank x < rank y) : r x < r y := by
    have bound : (idx x).val < m := (idx x).isLt
    have t := Nat.mul_le_mul_right m h
    rw [Nat.succ_mul] at t
    unfold r
    omega
  have inj : Function.Injective r := by
    intro x y eq
    rcases lt_trichotomy (rank x) (rank y) with h|h|h
    · exact False.elim ((ne_of_lt (mono h)) eq)
    · unfold r at eq
      rw [h] at eq
      exact idx.injective (Fin.ext (Nat.add_left_cancel eq))
    · exact False.elim ((ne_of_lt (mono h)) eq.symm)
  let prior (x : ι) := Finset.univ.filter (fun y => r y < r x)
  have card (x : ι) : (prior x).card < m := by
    have ss : prior x ⊂ Finset.univ := by
      refine ⟨Finset.subset_univ _,?_⟩
      intro h
      exact (Nat.lt_irrefl (r x)) (Finset.mem_filter.mp (h (Finset.mem_univ x))).2
    exact (Finset.card_lt_card ss).trans_eq Finset.card_univ
  let N := m-1
  have count : m=N+1 := by unfold N; omega
  let f (x : ι) : Vertex N := ⟨(prior x).card,by rw [← count]; exact card x⟩
  have sorted {x y : ι} (h : r x < r y) : f x < f y := by
    apply Finset.card_lt_card (s := prior x) (t := prior y)
    constructor
    · intro z hz
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,lt_trans (Finset.mem_filter.mp hz).2 h⟩
    · intro hy
      have mem : x ∈ prior y := Finset.mem_filter.mpr ⟨Finset.mem_univ _,h⟩
      exact Nat.lt_irrefl _ (Finset.mem_filter.mp (hy mem)).2
  have fi : Function.Injective f := by
    intro x y eq
    rcases lt_trichotomy (r x) (r y) with h|h|h
    · exact False.elim ((ne_of_lt (sorted h)) eq)
    · exact inj h
    · exact False.elim ((ne_of_lt (sorted h)) eq.symm)
  have bij := (Fintype.bijective_iff_injective_and_card f).mpr
    ⟨fi,by rw [Fintype.card_fin]; exact count⟩
  let e := Equiv.ofBijective f bij
  have earlier (x : ι) (nx : x ≠ root) : e (p x) < e x := sorted (mono (hp x nx))
  refine ⟨N,e,?_,earlier⟩
  obtain ⟨x,hx⟩ := e.surjective 0
  by_cases eq : x=root
  · exact eq ▸ hx
  · have bad := earlier x eq
    rw [hx] at bad
    exact False.elim ((not_lt_of_ge (Fin.zero_le _)) bad)

/-- Tree requirements before numbering. -/
def leafAt (root : ι) (p : ι → ι) (v : ι) : Prop :=
  ∀ w, w ≠ root → p w ≠ v

structure TreeData (n : Nat) (rows : List (List Bool)) (ι : Type) where
  root : ι
  parent : ι → ι
  rank : ι → Nat
  lab : ι → Fin n → Bool
  earlier : ∀ v, v ≠ root → rank (parent v) < rank v
  zero : ∀ j, lab root j = false
  addOnce : ∀ j, ∃! v, v ≠ root ∧ lab (parent v) j = false ∧ lab v j = true
  dropOnce : ∀ j v w, v ≠ root → w ≠ root →
    lab (parent v) j = true → lab v j = false →
    lab (parent w) j = true → lab w j = false → v = w
  hasRow : ∀ r ∈ rows, ∃ v, leafAt root parent v ∧ List.ofFn (lab v) = r
  onlyRows : ∀ v, leafAt root parent v → List.ofFn (lab v) ∈ rows

variable {n : Nat} {rows : List (List Bool)}
theorem TreeData.realize (t : TreeData n rows ι) (lengths : ∀ r ∈ rows, r.length = n) :
    OneDollo rows := by
  obtain ⟨N,e,zero,lt⟩ := numbering t.root t.parent t.rank t.earlier
  let p (v : Vertex N) := e (t.parent (e.symm v))
  let f (v : Vertex N) := t.lab (e.symm v)
  have nz (x : Vertex N) : x ≠ 0 ↔ e.symm x ≠ t.root := by
    constructor
    · intro h eq
      exact h ((e.apply_symm_apply x).symm.trans ((congrArg e eq).trans zero))
    · intro h eq
      exact h (e.injective ((e.apply_symm_apply x).trans (eq.trans zero.symm)))
  have pe (x : ι) : p (e x) = e (t.parent x) := by simp [p]
  have fe (x : ι) : f (e x) = t.lab x := by simp [f]
  have fp (v : Vertex N) : f (p v) = t.lab (t.parent (e.symm v)) := fe _
  have leaves (x : ι) : IsLeaf p (e x) ↔ leafAt t.root t.parent x := by
    constructor
    · intro h y ny eq
      have z : e y ≠ 0 := (nz _).mpr (by simpa using ny)
      exact h _ z (by rw [pe,eq])
    · intro h w nw eq
      exact h _ ((nz _).mp nw) (e.injective eq)
  refine ⟨n,lengths,N,p,f,?_,?_,?_,?_,?_,?_⟩
  · intro v nv
    have h := lt (e.symm v) ((nz _).mp nv)
    rw [e.apply_symm_apply] at h
    exact h
  · intro j
    rw [← zero,fe]
    exact t.zero j
  · intro j
    obtain ⟨x,⟨nx,bx,ax⟩,uniq⟩ := t.addOnce j
    refine ⟨e x,⟨(nz _).mpr (by simpa using nx),?_,?_⟩,?_⟩
    · rw [pe,fe]; exact bx
    · rw [fe]; exact ax
    · rintro v ⟨nv,bv,av⟩
      rw [fp] at bv
      have h := uniq (e.symm v) ⟨(nz _).mp nv,bv,av⟩
      exact (e.apply_symm_apply v).symm.trans (congrArg e h)
  · intro j v w nv nw bv av bw aw
    rw [fp] at bv bw
    exact e.symm.injective (t.dropOnce j (e.symm v) (e.symm w)
      ((nz _).mp nv) ((nz _).mp nw) bv av bw aw)
  · intro r m
    obtain ⟨x,hx,eq⟩ := t.hasRow r m
    exact ⟨e x,(leaves x).mpr hx,by rw [fe]; exact eq⟩
  · intro v hv
    obtain ⟨x,rfl⟩ := e.surjective v
    rw [fe]
    exact t.onlyRows _ ((leaves x).mp hv)
end DolloClosure

-- BuildTree

namespace DolloClosure
open Classical

variable {α : Type} {H : Family α}

abbrev Branch (H : Family α) := {a // H a ∧ ∃ i, a i}
abbrev Node (H : Family α) := Option (Option (Branch H))

def root (H : Family α) : Node H := none
def stem (H : Family α) : Node H := some none
def node (c : Branch H) : Node H := some (some c)

def immediate (c d : Branch H) : Prop :=
  strict c.val d.val ∧ ∀ ⦃a⦄, H a → strict c.val a → sub d.val a

variable (hf : finiteFamily H) (hl : laminar H) (ha : anchors H)

theorem parent_exists (hf : finiteFamily H) (hl : laminar H) (ha : anchors H)
    (c : Branch H) (nt : c.val ≠ fullC) : ∃ d, immediate c d := by
  obtain ⟨l,mem⟩ := hf
  have ct : strict c.val fullC := ⟨fun _ _ => True.intro,
    fun e => nt (sub_equal (fun _ _ => True.intro) e)⟩
  obtain ⟨d,⟨hd,cd⟩,_,sm⟩ := minimal_aux strict (fun _ _ _ => strict.trans)
    strict_irrefl (fun d => H d ∧ strict c.val d) l (x := fullC) ⟨ha.1,ct⟩
  obtain ⟨i,ci⟩ := c.property.2
  refine ⟨⟨d,hd,i,cd.1 i ci⟩,cd,?_⟩
  intro a aa ca
  rcases hl hd aa with da|ad|dis
  · exact da
  · exact Classical.byContradiction (fun nda =>
      sm a (mem aa) ⟨aa,ca⟩ ⟨ad,nda⟩)
  · exact False.elim (dis i (cd.1 i ci) (ca.1 i ci))

noncomputable def up (hf : finiteFamily H) (hl : laminar H) (ha : anchors H)
    (c : Branch H) (nt : c.val ≠ fullC) : Branch H :=
  Classical.choose (parent_exists hf hl ha c nt)

theorem up_spec (c : Branch H) (nt : c.val ≠ fullC) :
    immediate c (up hf hl ha c nt) :=
  Classical.choose_spec (parent_exists hf hl ha c nt)

noncomputable def parent (hf : finiteFamily H) (hl : laminar H) (ha : anchors H) :
    Node H → Node H
  | none => none
  | some none => none
  | some (some c) => if nt : c.val = fullC then stem H else node (up hf hl ha c nt)

theorem above_parent {c : Branch H} {a : Cluster α} (aa : H a) (ca : strict c.val a) :
    ∃ d, parent hf hl ha (node c) = node d ∧ immediate c d ∧ sub d.val a := by
  have nt : c.val ≠ fullC := fun e => ca.2 (fun _ _ => by rw [e]; trivial)
  have spec := up_spec hf hl ha c nt
  exact ⟨_,by simp [parent,node,nt],spec,spec.2 aa ca⟩

theorem parent_actual {c d : Branch H} (h : parent hf hl ha (node c) = node d) :
    immediate c d := by
  by_cases top : c.val = fullC
  · simp [parent,node,stem,top] at h
  · have e : up hf hl ha c top = d := by simpa [parent,node,top] using h
    exact e ▸ up_spec hf hl ha c top

theorem parent_stem {c : Branch H} :
    parent hf hl ha (node c) = stem H ↔ c.val = fullC := by
  by_cases top : c.val = fullC <;> simp [parent,node,stem,top]

variable [Fintype α]
noncomputable def leavesIn (a : Cluster α) : Finset α := Finset.univ.filter a

noncomputable def level : Node H → Nat
  | none => 0
  | some none => 1
  | some (some c) => Fintype.card α + 2 - (leavesIn c.val).card

theorem earlier (v : Node H) (nv : v ≠ root H) :
    level (parent hf hl ha v) < level v := by
  rcases v with _|(_|c)
  · exact False.elim (nv rfl)
  · exact Nat.zero_lt_one
  have le := Finset.card_le_univ (leavesIn c.val)
  by_cases top : c.val = fullC
  · rw [show parent hf hl ha (some (some c)) = stem H from
      (parent_stem hf hl ha).mpr top]
    simp only [level,stem]
    omega
  let d := up hf hl ha c top
  have dc : strict c.val d.val := (up_spec hf hl ha c top).1
  have ss : leavesIn c.val ⊂ leavesIn d.val := by
    refine ⟨fun x h => Finset.mem_filter.mpr ⟨Finset.mem_univ _,dc.1 x
      (Finset.mem_filter.mp h).2⟩,?_⟩
    intro e
    exact dc.2 (fun x dx => (Finset.mem_filter.mp
      (e (Finset.mem_filter.mpr ⟨Finset.mem_univ x,dx⟩))).2)
  have lt := Finset.card_lt_card ss
  have e : parent hf hl ha (some (some c)) = node d := by simp [parent,top,d]
  rw [e]
  simp only [level,node]
  omega

def tip (ha : anchors H) (i : α) : Branch H := ⟨singletonC i,ha.2.2 i,i,rfl⟩
def whole (ha : anchors H) (i : α) : Branch H := ⟨fullC,ha.1,i,True.intro⟩

omit [Fintype α] in
theorem tip_leaf (i : α) : leafAt (root H) (parent hf hl ha) (node (tip ha i)) := by
  intro w nw e
  rcases w with _|(_|c)
  · exact nw rfl
  · cases e
  have h := (parent_actual hf hl ha (c := c) (d := tip ha i) e).1
  obtain ⟨x,cx⟩ := c.property.2
  have xi : x = i := h.1 x cx
  apply h.2
  intro y hy
  have yi : y = i := hy
  exact (xi.trans yi.symm) ▸ cx

omit [Fintype α] in
theorem leaf_tip (i : α) (v : Node H) (lv : leafAt (root H) (parent hf hl ha) v) :
    ∃ j, v = node (tip ha j) := by
  rcases v with _|(_|c)
  · exact False.elim (lv (stem H) (by simp [stem,root]) rfl)
  · exact False.elim (lv (node (whole ha i)) (by simp [node,root])
      ((parent_stem hf hl ha).mpr rfl))
  obtain ⟨x,cx⟩ := c.property.2
  have sc : sub (singletonC x) c.val := by
    intro y hy
    change y=x at hy
    exact hy.symm ▸ cx
  by_cases small : sub c.val (singletonC x)
  · have eq : c = tip ha x := Subtype.ext (sub_equal small sc)
    exact ⟨x,congrArg node eq⟩
  have hfCopy := hf
  obtain ⟨l,mem⟩ := hfCopy
  obtain ⟨a,⟨aa,ac,ax⟩,_,mx⟩ :=
    minimal_aux (fun (a b : Cluster α) => strict b a)
      (fun _ _ _ u v => strict.trans v u) strict_irrefl
      (fun z => H z ∧ strict z c.val ∧ z x) l (x := singletonC x)
      ⟨ha.2.2 x,⟨sc,small⟩,rfl⟩
  let b : Branch H := ⟨a,aa,x,ax⟩
  obtain ⟨d,pd,bd,dc⟩ := above_parent hf hl ha (c := b) c.property.1 ac
  have cd : sub c.val d.val := Classical.byContradiction (fun ncd =>
    mx d.val (mem d.property.1) ⟨d.property.1,⟨dc,ncd⟩,bd.1.1 x ax⟩ bd.1)
  have eq : d = c := Subtype.ext (sub_equal dc cd)
  exact False.elim (lv (node b) (by simp [node,root]) (pd.trans (congrArg node eq)))

end DolloClosure

-- Characters

namespace DolloClosure
open Classical
variable {α : Type} {H : Family α} {g b s : Cluster α}

def traitOK (hf : finiteFamily H) (hl : laminar H) (ha : anchors H)
    (s : Cluster α) (f : Node H → Bool) : Prop :=
  f (root H) = false ∧
  (∃! v, v ≠ root H ∧ f (parent hf hl ha v) = false ∧ f v = true) ∧
  (∀ v w, v ≠ root H → w ≠ root H →
    f (parent hf hl ha v) = true → f v = false →
    f (parent hf hl ha w) = true → f w = false → v = w) ∧
  ∀ i, f (node (tip ha i)) = true ↔ s i

/-- Empty support gains on the stem and loses before the top clade. -/
def blank : Node H → Bool
  | some none => true
  | _ => false

noncomputable def signal (g b : Cluster α) : Node H → Bool
  | some (some c) => decide (sub c.val g ∧ ¬ sub c.val b)
  | _ => false

variable (hf : finiteFamily H) (hl : laminar H) (ha : anchors H)

theorem blank_ok : traitOK hf hl ha emptyC blank := by
  refine ⟨rfl,⟨stem H,⟨by simp [stem,root],rfl,rfl⟩,?_⟩,?_,?_⟩
  · rintro (_|(_|c)) h
    · cases h.2.2
    · rfl
    · cases h.2.2
  · have all (v : Node H) (h : blank (parent hf hl ha v) = true) :
        ∃ c, v = node c ∧ c.val = fullC := by
      rcases v with _|(_|c)
      · cases h
      · cases h
      by_cases t : c.val = fullC
      · exact ⟨c,rfl,t⟩
      · simp [parent,t,node,blank] at h
    intro v w _ _ a _ d _
    obtain ⟨c,rfl,e⟩ := all v a
    obtain ⟨z,rfl,u⟩ := all w d
    exact congrArg node (Subtype.ext (e.trans u.symm))
  · intro i
    exact ⟨fun h => Bool.noConfusion h,fun h => False.elim h⟩

theorem lit (c : Branch H) :
    signal g b (node c) = true ↔ sub c.val g ∧ ¬ sub c.val b := by
  simp [signal,node]

theorem parent_unlit (c : Branch H) (e : c.val = g) :
    signal g b (parent hf hl ha (node c)) = false := by
  by_cases t : c.val = fullC
  · rw [(parent_stem hf hl ha).mpr t]
    rfl
  · have no : ¬ sub (up hf hl ha c t).val g := by
      rw [← e]
      exact (up_spec hf hl ha c t).1.2
    simp [parent,node,t,signal,no]

theorem only_gain (hg : H g) (c : Branch H)
    (prev : signal g b (parent hf hl ha (node c)) = false)
    (now : signal g b (node c) = true) : c.val = g := by
  have litC := (lit c).mp now
  by_cases gc : sub g c.val
  · exact sub_equal litC.1 gc
  obtain ⟨d,pd,cd,dg⟩ := above_parent hf hl ha hg (show strict c.val g from ⟨litC.1,gc⟩)
  have flash : signal g b (node d) = true :=
    (lit d).mpr ⟨dg,fun db => litC.2 (cd.1.1.trans db)⟩
  rw [pd,flash] at prev
  contradiction

theorem only_loss (hb : H b) (v : Node H)
    (prev : signal g b (parent hf hl ha v) = true)
    (now : signal g b v = false) : ∃ c, v = node c ∧ c.val = b := by
  rcases v with _|(_|c)
  · cases prev
  · cases prev
  by_cases top : c.val = fullC
  · simp [parent,top,stem,signal] at prev
  let d := up hf hl ha c top
  have pd : parent hf hl ha (node c) = node d := by simp [parent,node,d,top]
  change signal g b (parent hf hl ha (node c)) = true at prev
  rw [pd] at prev
  have dOn := (lit d).mp prev
  have cd : immediate c d := up_spec hf hl ha c top
  have cg : sub c.val g := cd.1.1.trans dOn.1
  have cb : sub c.val b := by
    apply Classical.byContradiction
    intro ncb
    have e : signal g b (node c) = true := (lit c).mpr ⟨cg,ncb⟩
    exact Bool.noConfusion (now.symm.trans e)
  have bc : sub b c.val := Classical.byContradiction
    (fun bad => dOn.2 (cd.2 hb ⟨cb,bad⟩))
  exact ⟨c,rfl,sub_equal cb bc⟩

theorem signal_ok (hg : H g) (hb : H b) (x : α) (gx : g x) (nbx : ¬ b x) :
    traitOK hf hl ha (minus g b) (signal g b) := by
  let G : Branch H := ⟨g,hg,x,gx⟩
  refine ⟨rfl,⟨node G,⟨by simp [node,root],parent_unlit hf hl ha G rfl,?_⟩,?_⟩,?_,?_⟩
  · exact (lit G).mpr ⟨fun _ h => h,fun gb => nbx (gb x gx)⟩
  · rintro (_|(_|c)) h
    · cases h.2.2
    · cases h.2.2
    · exact congrArg node (Subtype.ext (only_gain hf hl ha hg c h.2.1 h.2.2))
  · intro v w _ _ a a' d d'
    obtain ⟨c,rfl,cb⟩ := only_loss hf hl ha hb v a a'
    obtain ⟨z,rfl,zb⟩ := only_loss hf hl ha hb w d d'
    exact congrArg node (Subtype.ext (cb.trans zb.symm))
  · intro i
    rw [lit]
    have one (z : Cluster α) : sub (tip ha i).val z ↔ z i := by
      constructor
      · exact fun h => h i rfl
      · intro zi j hj
        change j=i at hj
        exact hj.symm ▸ zi
    rw [one,one]
    rfl

theorem character (h : displays H s) :
    ∃ f, traitOK hf hl ha s f := by
  rcases h with ⟨g,b,hg,hb,_,rfl⟩
  by_cases nonempty : ∃ i, minus g b i
  · obtain ⟨i,gi,nb⟩ := nonempty
    exact ⟨_,signal_ok hf hl ha hg hb i gi nb⟩
  have e : minus g b = emptyC :=
    sub_equal (fun i hi => False.elim (nonempty ⟨i,hi⟩)) (fun _ h => False.elim h)
  rw [e]
  exact ⟨blank,blank_ok hf hl ha⟩

end DolloClosure

-- Matrix

namespace DolloClosure
open Bio.Dollo1
open Classical

variable {n : Nat} {rows : List (List Bool)}

theorem row_eq {i : Fin rows.length} {f : Fin n → Bool} (len : (rows.get i).length = n)
    (h : ∀ j, f j = true ↔ clade (column rows j) i) :
    List.ofFn f = rows.get i := by
  apply List.ext_getElem (by simp only [List.length_ofFn,len])
  intro k hk kr
  have lt : k < n := by simpa only [len] using kr
  have e := h ⟨k,lt⟩
  rw [column_bit] at e
  simp only [List.getElem?_eq_getElem kr,Option.some.injEq] at e
  rw [List.getElem_ofFn]
  exact Bool.eq_iff_iff.mpr e

theorem to_tree (hne : rows ≠ []) (len : ∀ r ∈ rows, r.length = n)
    (yes : feasible (denote (columns rows n))) : OneDollo rows := by
  obtain ⟨H,hf,hl,ha,fit⟩ := yes
  have get (j : Fin n) := character hf hl ha (fit (denote_mem.mpr (column_mem rows j)))
  let f (v : Node H) (j : Fin n) := Classical.choose (get j) v
  have ok (j : Fin n) : traitOK hf hl ha (clade (column rows j)) (fun v => f v j) :=
    Classical.choose_spec (get j)
  have eq (i : Fin rows.length) : List.ofFn (f (node (tip ha i))) = rows.get i :=
    row_eq (len _ (List.get_mem _ i)) (fun j => (ok j).2.2.2 i)
  let i₀ : Fin rows.length := ⟨0,List.length_pos_of_ne_nil hne⟩
  have has (r : List Bool) (m : r ∈ rows) :
      ∃ v, leafAt (root H) (parent hf hl ha) v ∧ List.ofFn (f v) = r := by
    obtain ⟨i,hi⟩ := List.mem_iff_get.mp m
    exact ⟨_,tip_leaf hf hl ha i,(eq i).trans hi⟩
  have only (v : Node H) (lv : leafAt (root H) (parent hf hl ha) v) :
      List.ofFn (f v) ∈ rows := by
    obtain ⟨i,rfl⟩ := leaf_tip hf hl ha i₀ v lv
    rw [eq]
    exact List.get_mem _ i
  let t : TreeData n rows (Node H) :=
    ⟨root H,parent hf hl ha,level,f,earlier hf hl ha,fun j => (ok j).1,
      fun j => (ok j).2.1,fun j => (ok j).2.2.1,has,only⟩
  exact t.realize len

/-- Accept precisely the nonempty rectangular matrices with a display. -/
def decideDollo : List (List Bool) → Bool
  | [] => false
  | r :: rs =>
    if (r :: rs).all (fun x => decide (x.length = r.length)) then
      recognize (columns (r :: rs) r.length)
    else false

theorem decideDollo_correct (rows : List (List Bool)) :
    OneDollo rows ↔ decideDollo rows = true := by
  cases rows with
  | nil =>
    constructor
    · rintro ⟨_,_,_,_,_,h⟩
      exact False.elim (tree_nonempty h rfl)
    · intro h
      cases h
  | cons r rs =>
    have eq : decideDollo (r::rs) = true ↔
        (∀ x ∈ r::rs, x.length = r.length) ∧
        feasible (denote (columns (r::rs) r.length)) := by
      simp [decideDollo,List.all_eq_true,recognize_correct]
    rw [eq]
    constructor
    · rintro ⟨m,lens,N,p,f,h⟩
      have e : r.length = m := lens _ (by simp)
      subst m
      exact ⟨lens,from_tree h⟩
    · rintro ⟨lens,h⟩
      exact to_tree (by simp) lens h

end DolloClosure

#check DolloClosure.decideDollo_correct
#print axioms DolloClosure.decideDollo_correct
```
