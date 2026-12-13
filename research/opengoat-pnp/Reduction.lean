import Mathlib

theorem OG.Split.S20723434d9854fd52a55f264d977a5d3 : (∀ (m r s : ℕ) (Y : Finset (Fin m)) (F G : Finset (Fin m) → ℤ), r + s < Y.card →
    (∀ x ⊆ Y, r < x.card → (∑ t ∈ x.powerset, (-1 : ℤ)^t.card * F t) = 0) →
    (∀ x ⊆ Y, s < x.card → (∑ t ∈ x.powerset, (-1 : ℤ)^t.card * G t) = 0) →
    (∑ t ∈ Y.powerset, (-1 : ℤ)^t.card * (F t * G t)) = 0) → (∀ (m a b : ℕ) (Y : Finset (Fin m)) (U V D E : Finset (Fin m) → ℤ),
  let cap := fun (d : ℕ) (H : Finset (Fin m) → ℤ) =>
    ∀ s ⊆ Y, d < s.card → (∑ t ∈ s.powerset, (-1 : ℤ)^t.card * H t) = 0
  2 ≤ a → 2 ≤ b → a+b = Y.card+1 → U ∅ = 1 → V ∅ = 1 →
  (∀ t ⊆ Y, 0 < U t ∧ 0 < U t + D t ∧ U t * V t = (2 : ℤ)^t.card ∧
    (U t + D t) * (V t + E t) = (2 : ℤ)^(t.card+1)) →
  cap a U → cap b V → cap (a-1) D → cap (b-1) E →
  ∀ t ⊆ Y, (-1 : ℤ)^t.card ≠ (-1 : ℤ)^Y.card → 0 ≤ D t) → (∀ (m a b : ℕ) (Y : Finset (Fin m)) (U V D E : Finset (Fin m) → ℤ),
  let cap := fun (d : ℕ) (H : Finset (Fin m) → ℤ) =>
    ∀ s ⊆ Y, d < s.card → (∑ t ∈ s.powerset, (-1 : ℤ)^t.card * H t) = 0
  2 ≤ a → a ≤ b → a+b = Y.card+1 → U ∅ = 1 → V ∅ = 1 →
  (∀ t ⊆ Y, 0 < U t ∧ 0 < U t + D t ∧ U t * V t = (2 : ℤ)^t.card ∧
    (U t + D t) * (V t + E t) = (2 : ℤ)^(t.card+1)) →
  cap a U → cap b V → cap (a-1) D → cap (b-1) E →
  0 ≤ ∑ t ∈ Y.powerset, D t * E t) := by
  intro alt mono m a b Y U V D E cap ha hab hn hu hv hp hU hV hD hE
  have hb : 2 ≤ b := ha.trans hab
  have cancel := alt m (a-1) (b-1) Y D E (by omega) hD hE
  have left := mono m a b Y U V D E ha hb hn hu hv hp hU hV hD hE
  have right := mono m b a Y V U E D hb ha (by omega) hv hu (by
    intro t ht
    obtain ⟨h, h', eq, eq'⟩ := hp t ht
    have pv : 0 < V t := pos_of_mul_pos_right (eq.symm ▸ (show (0 : ℤ) < 2^t.card by positivity)) h.le
    have pv' : 0 < V t + E t := pos_of_mul_pos_right
      (eq'.symm ▸ (show (0 : ℤ) < 2^(t.card+1) by positivity)) h'.le
    exact ⟨pv, pv', (mul_comm _ _).trans eq, (mul_comm _ _).trans eq'⟩) hV hU hE hD
  -- The top alternating coefficient vanishes. Subtract its signed value
  -- so the whole parity class containing Y has weight zero.
  have sign (n : ℕ) : (-1 : ℤ)^n = 1 ∨ (-1 : ℤ)^n = -1 := by
    induction n with
    | zero => simp
    | succ n ih => rw [pow_succ]; rcases ih with h | h <;> simp [h]
  have total : 0 ≤ (∑ t ∈ Y.powerset, D t * E t) -
      (-1 : ℤ)^Y.card * (∑ t ∈ Y.powerset, (-1 : ℤ)^t.card * (D t * E t)) := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_nonneg ?_
    intro t ht
    have sub := Finset.mem_powerset.mp ht
    by_cases same : (-1 : ℤ)^t.card = (-1 : ℤ)^Y.card
    · rw [same]
      rcases sign Y.card with H | H <;> simp [H]
    · have hde := mul_nonneg (left t sub same) (right t sub same)
      rcases sign Y.card with H | H <;> rcases sign t.card with K | K <;>
        simp only [H, K, one_mul, neg_one_mul] at same ⊢ <;> omega
  rwa [cancel, mul_zero, sub_zero] at total
