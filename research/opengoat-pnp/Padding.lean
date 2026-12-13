import Mathlib

theorem overhead : ∀ A d : ℕ, ∃ t : ℕ, ∀ k : ℕ, t ≤ k → A*(k+1)^d ≤ 2^k := by
  intro A d
  have h := (isLittleO_pow_const_const_pow_of_one_lt (R := ℝ) d
    (show (1 : ℝ) < 2 by norm_num)).const_mul_left (2 * (A : ℝ))
  obtain ⟨t, ht⟩ := Filter.eventually_atTop.mp (h.bound (show (0 : ℝ) < 1 by norm_num))
  refine ⟨t, ?_⟩
  intro k hk
  have h' := ht (k+1) (Nat.le.step hk)
  change ‖2 * (A : ℝ) * ((↑(k+1) : ℝ) ^ d)‖ ≤ 1 * ‖(2 : ℝ)^(k+1)‖ at h'
  rw [one_mul, Real.norm_of_nonneg (by positivity), Real.norm_of_nonneg (by positivity),
    pow_succ] at h'
  have hh : 2 * A * (k+1)^d ≤ 2^k * 2 := by exact_mod_cast h'
  rw [Nat.mul_assoc, Nat.mul_comm (2^k)] at hh
  exact Nat.le_of_mul_le_mul_left hh (by decide)

theorem idx : ∀ k t N : ℕ, (t+1)*2^t ≤ N → N < (k+2)*2^(k+1) → t ≤ k := by
  intro k t N ht hk
  by_contra! h
  have hi : (k+2)*2^(k+1) ≤ (t+1)*2^t :=
    Nat.mul_le_mul (by omega) (Nat.pow_le_pow_right (by decide) h)
  exact (not_lt_of_ge (hi.trans ht)) hk

theorem balanced : ∀ N : ℕ, 1 ≤ N → ∃ k : ℕ, (k+1)*2^k ≤ N ∧ N < (k+2)*2^(k+1) ∧ N < 4*((k+1)*2^k) := by
  intro N hN
  let R := (Finset.range (N+1)).filter (fun k => (k+1)*2^k ≤ N)
  have hr : R.Nonempty := ⟨0, by simpa [R] using hN⟩
  let k := R.max' hr
  have hk : k ∈ R := Finset.max'_mem _ _
  refine ⟨k, (Finset.mem_filter.mp hk).2, ?_⟩
  have hi : N < (k+2)*2^(k+1) := by
    by_contra! h
    have hb := (Nat.le_mul_of_pos_right (k+2) (show 0 < 2^(k+1) by positivity)).trans h
    have hm : k+1 ∈ R := Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), h⟩
    exact (Nat.not_succ_le_self k) (Finset.le_max' R _ hm)
  refine ⟨hi, hi.trans_le ?_⟩
  rw [Nat.pow_succ]
  nlinarith [Nat.zero_le (k*2^k)]

theorem common : ∀ c r : ℕ, ∃ t : ℕ, ∀ k : ℕ, t ≤ k → 2*(c*(k+1)^c) ≤ 2^k ∧ (128*c*3^c*(k+1)^(2*c+3))^r ≤ 2^k := by
  intro c r
  obtain ⟨x, hx⟩ := overhead (2*c) c
  obtain ⟨y, hy⟩ := overhead ((128*c*3^c)^r) ((2*c+3)*r)
  refine ⟨max x y, fun k hk => ?_⟩
  obtain ⟨h1,h2⟩ := max_le_iff.mp hk
  constructor
  · rw [← Nat.mul_assoc]
    exact hx k h1
  · rw [Nat.mul_pow, ← Nat.pow_mul]
    exact hy k h2

theorem padding : ∀ c r : ℕ, 1 ≤ c → 1 ≤ r → ∃ t : ℕ, ∀ N k L : ℕ,
    t ≤ N → (k+1)*2^k ≤ N → N < (k+2)*2^(k+1) →
    2^k * (2^k)^2 ≤ c*(k+1)^c*(L*(Nat.log 2 L + 1)^c + (2^k)^2) →
    N^(3*r-1) ≤ L^r := by
  intro c r hc hr
  -- One exponential factor will pay for the r-th power of the whole polynomial.
  obtain ⟨m, hm⟩ := overhead ((128*c*3^c)^r) ((3+(c+c))*r)
  refine ⟨(m+2)*2^(m+1), ?_⟩
  intro N k L ht hlow hhigh h
  have hmk : m ≤ k := by
    by_contra! hkm
    have hbound : (k+2)*2^(k+1) ≤ (m+2)*2^(m+1) :=
      Nat.mul_le_mul (by omega) (Nat.pow_le_pow_right (by decide) (by omega))
    exact (not_lt_of_ge (hbound.trans ht)) hhigh
  let X := 2^k
  let F := c*(k+1)^c*(3*(k+1))^c
  let W := (4*(k+1))^3*(2*F)
  have hcpos : 0 < c := hc
  have hX : 0 < X := by unfold X; positivity
  have hF : 0 < F := by unfold F; positivity
  have hXN : X ≤ N := (Nat.le_mul_of_pos_left X (Nat.succ_pos k)).trans hlow
  have hNX : N ≤ (4*(k+1))*X := by
    calc
      N ≤ (k+2)*2^(k+1) := hhigh.le
      _ = ((k+2)*2)*X := by unfold X; rw [Nat.pow_succ]; ring
      _ ≤ _ := Nat.mul_le_mul_right X (by omega)
  have hW : W^r ≤ X := by
    have hw : W = (128*c*3^c)*(k+1)^(3+(c+c)) := by
      unfold W F
      rw [Nat.mul_pow, Nat.mul_pow 3, Nat.pow_add, Nat.pow_add]
      ring
    rw [hw, Nat.mul_pow, ← Nat.pow_mul]
    exact hm k hmk
  have hFX : 2*F ≤ X := by
    have hl : 2*F ≤ W := Nat.le_mul_of_pos_left _ (by positivity)
    exact hl.trans ((Nat.le_self_pow (by omega : r ≠ 0) W).trans hW)
  -- L above the cube is already large enough. Below it, the logarithm is small.
  have hcore : X^3 ≤ F*(L+X^2) := by
    by_cases hL : L ≤ X^3
    · have hlog : Nat.log 2 L ≤ k*3 := by
        calc
          Nat.log 2 L ≤ Nat.log 2 (X^3) := Nat.log_mono_right hL
          _ = k*3 := by unfold X; rw [← Nat.pow_mul, Nat.log_pow (by decide)]
      have hpow : (Nat.log 2 L + 1)^c ≤ (3*(k+1))^c :=
        Nat.pow_le_pow_left (by omega) c
      have hpos : 0 < (3*(k+1))^c := by positivity
      calc
        X^3 = X*X^2 := by ring
        _ ≤ c*(k+1)^c*(L*(Nat.log 2 L + 1)^c + X^2) := h
        _ ≤ c*(k+1)^c*(L*(3*(k+1))^c + X^2*(3*(k+1))^c) :=
          Nat.mul_le_mul_left _ (Nat.add_le_add (Nat.mul_le_mul_left _ hpow)
            (Nat.le_mul_of_pos_right _ hpos))
        _ = F*(L+X^2) := by unfold F; ring
    · exact (show X^3 ≤ L+X^2 by omega).trans (Nat.le_mul_of_pos_left _ hF)
  -- Absorb the additive square using twice the overhead.
  have habs : X^3 ≤ 2*F*L := by
    have hsmall : 2*F*X^2 ≤ X^3 := by
      calc
        2*F*X^2 ≤ X*X^2 := Nat.mul_le_mul_right _ hFX
        _ = X^3 := by ring
    rw [Nat.mul_add] at hcore
    rw [Nat.mul_assoc] at hsmall ⊢
    omega
  have hcube : N^3 ≤ W*L := by
    calc
      N^3 ≤ ((4*(k+1))*X)^3 := Nat.pow_le_pow_left hNX _
      _ = (4*(k+1))^3*X^3 := Nat.mul_pow _ _ _
      _ ≤ (4*(k+1))^3*(2*F*L) := Nat.mul_le_mul_left _ habs
      _ = W*L := by unfold W; ring
  apply Nat.le_of_mul_le_mul_left _ (hX.trans_le hXN)
  calc
    N*N^(3*r-1) = N^(3*r) := by
      rw [Nat.mul_comm, ← Nat.pow_succ]
      congr 1
      omega
    _ = (N^3)^r := Nat.pow_mul _ _ _
    _ ≤ (W*L)^r := Nat.pow_le_pow_left hcube _
    _ = W^r * L^r := Nat.mul_pow _ _ _
    _ ≤ N * L^r := Nat.mul_le_mul_right _ (hW.trans hXN)
