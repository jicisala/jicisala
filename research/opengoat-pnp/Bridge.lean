import Mathlib

theorem bridge : (let D := (fun i j : Fin 4 => if i = j ∨ (i = 1 ∧ j = 0) ∨ (i = 3 ∧ (j = 0 ∨ j = 1)) then (1 : ℚ) else 0)
  ∀ e : ℚ, (∃ A : Fin 4 → Fin 4 → ℚ, (∀ i j, |A i j - D i j| ≤ e) ∧ (∃ u v w f g h : Fin 4 → ℚ, ∀ i j, A i j = u i*f j + v i*g j + w i*h j)) ↔ 1/6 ≤ e) := by
  intro D e
  constructor
  · rintro ⟨A, ha, u, v, w, f, g, h, hA⟩
    let F : Fin 4 → Fin 3 → ℚ := fun i => ![f i, g i, h i]
    have nd : ¬LinearIndependent ℚ F := by
      intro hli
      have hc := hli.fintype_card_le_finrank
      simp at hc
    rw [Fintype.linearIndependent_iff] at nd
    push Not at nd
    obtain ⟨x, hx, i, hi⟩ := nd
    have hf := congrFun hx 0
    have hg := congrFun hx 1
    have hh := congrFun hx 2
    simp [Fin.sum_univ_four, F] at hf hg hh
    have hzero (r : Fin 4) : A r 0 * x 0 + A r 1 * x 1 + A r 2 * x 2 + A r 3 * x 3 = 0 := by
      simp only [hA]
      linear_combination u r * hf + v r * hg + w r * hh
    let L := |x 0| + |x 1| + |x 2| + |x 3|
    have hrow (r : Fin 4) :
        |D r 0 * x 0 + D r 1 * x 1 + D r 2 * x 2 + D r 3 * x 3| ≤ e * L := by
      have ht (j : Fin 4) : |(D r j - A r j) * x j| ≤ e * |x j| := by
        rw [abs_mul, abs_sub_comm]
        exact mul_le_mul_of_nonneg_right (ha r j) (abs_nonneg _)
      have heq : D r 0 * x 0 + D r 1 * x 1 + D r 2 * x 2 + D r 3 * x 3 =
          (D r 0 - A r 0) * x 0 + (D r 1 - A r 1) * x 1 +
          (D r 2 - A r 2) * x 2 + (D r 3 - A r 3) * x 3 := by
        linear_combination hzero r
      rw [heq]
      simp only [L, mul_add]
      exact (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans
        (add_le_add ((abs_add_le _ _).trans (add_le_add (ht 0) (ht 1))) (ht 2))) (ht 3))
    have h0 := hrow 0
    have h1 := hrow 1
    have h2 := hrow 2
    have h3 := hrow 3
    norm_num [D] at h0 h1 h2 h3
    have hx1 := abs_add_le (x 0 + x 1) (-x 0)
    rw [show x 0 + x 1 + -x 0 = x 1 by ring, abs_neg] at hx1
    have hx3 := abs_add_le (x 0 + x 1 + x 3) (-(x 0 + x 1))
    rw [show x 0 + x 1 + x 3 + -(x 0 + x 1) = x 3 by ring, abs_neg] at hx3
    have hpos : 0 < L := by
      unfold L
      fin_cases i <;> norm_num at hi <;>
        linarith only [abs_pos.mpr hi, abs_nonneg (x 0), abs_nonneg (x 1), abs_nonneg (x 2), abs_nonneg (x 3)]
    have hL : L = |x 0| + |x 1| + |x 2| + |x 3| := rfl
    have hs : L ≤ 6 * (e * L) := by
      linarith only [hL, h0, h1, h2, h3, hx1, hx3]
    apply le_of_mul_le_mul_right _ hpos
    linarith only [hs]
  · intro he
    let u : Fin 4 → ℚ := ![5/6, 7/6, -1/6, 5/6]
    let v : Fin 4 → ℚ := ![1/6, 5/6, 1/6, 7/6]
    let w : Fin 4 → ℚ := ![-1/6, 1/6, 5/6, -1/6]
    let f : Fin 4 → ℚ := ![1, 0, 0, -1/2]
    let g : Fin 4 → ℚ := ![0, 1, 0, 1]
    let h : Fin 4 → ℚ := ![0, 0, 1, -1/2]
    refine ⟨fun i j => u i*f j + v i*g j + w i*h j, ?_, u, v, w, f, g, h, fun _ _ => rfl⟩
    intro i j
    apply le_trans _ he
    fin_cases i <;> fin_cases j <;> norm_num [u, v, w, f, g, h, D]
