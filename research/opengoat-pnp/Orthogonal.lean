import Mathlib

theorem orthogonal : ∀ (m r s : ℕ) (Y : Finset (Fin m)) (F G : Finset (Fin m) → ℤ), r + s < Y.card →
    (∀ x ⊆ Y, r < x.card → (∑ t ∈ x.powerset, (-1 : ℤ)^t.card * F t) = 0) →
    (∀ x ⊆ Y, s < x.card → (∑ t ∈ x.powerset, (-1 : ℤ)^t.card * G t) = 0) →
    (∑ t ∈ Y.powerset, (-1 : ℤ)^t.card * (F t * G t)) = 0 := by
  intro m
  let alt (H : Finset (Fin m) → ℤ) (x : Finset (Fin m)) :=
    ∑ t ∈ x.powerset, (-1 : ℤ)^t.card * H t
  let diff (a : Fin m) (H : Finset (Fin m) → ℤ) := fun t => H t - H (insert a t)
  have split (H : Finset (Fin m) → ℤ) (a : Fin m) (x : Finset (Fin m)) (ha : a ∉ x) :
      alt H (insert a x) = alt (diff a H) x := by
    unfold alt diff
    rw [Finset.sum_powerset_insert ha, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro t ht
    rw [Finset.card_insert_of_notMem (Finset.notMem_mono (Finset.mem_powerset.mp ht) ha),
        pow_succ]
    ring
  have main (Y : Finset (Fin m)) (r s : ℤ) (F G : Finset (Fin m) → ℤ)
      (hrs : r + s < (Y.card : ℤ))
      (hf : ∀ x ⊆ Y, r < (x.card : ℤ) → alt F x = 0)
      (hg : ∀ x ⊆ Y, s < (x.card : ℤ) → alt G x = 0) :
      alt (fun t => F t * G t) Y = 0 := by
    induction Y using Finset.induction_on generalizing r s F G with
    | empty =>
      simp only [Finset.card_empty, Nat.cast_zero] at hrs
      rcases show r < 0 ∨ s < 0 by omega with hr | hs
      · have hz := hf ∅ (by simp) (by simpa)
        simp [alt] at hz
        simp [alt, hz]
      · have hz := hg ∅ (by simp) (by simpa)
        simp [alt] at hz
        simp [alt, hz]
    | @insert a Y ha ih =>
      rw [Finset.card_insert_of_notMem ha] at hrs
      have hdiff (H : Finset (Fin m) → ℤ) (d : ℤ)
          (hd : ∀ x ⊆ insert a Y, d < (x.card : ℤ) → alt H x = 0) :
          ∀ x ⊆ Y, d - 1 < (x.card : ℤ) → alt (diff a H) x = 0 := by
        intro x hx hd'
        have hn := Finset.notMem_mono hx ha
        rw [← split H a x hn]
        apply hd _ (Finset.insert_subset_insert a hx)
        rw [Finset.card_insert_of_notMem hn]
        omega
      have hleft : ∀ x ⊆ Y, r < (x.card : ℤ) → alt F x = 0 :=
        fun x hx => hf x (hx.trans (Finset.subset_insert _ _))
      have hright : ∀ x ⊆ Y, s < (x.card : ℤ) → alt (fun t => G (insert a t)) x = 0 := by
        intro x hx hs
        have h0 := hg x (hx.trans (Finset.subset_insert _ _)) hs
        have h1 := hdiff G s hg x hx (by omega)
        simp only [alt, diff, mul_sub, Finset.sum_sub_distrib] at h0 h1 ⊢
        rw [h0, zero_sub, neg_eq_zero] at h1
        exact h1
      have first := ih (r - 1) s (diff a F) (fun t => G (insert a t))
        (by omega) (hdiff F r hf) hright
      have second := ih r (s - 1) F (diff a G) (by omega) hleft (hdiff G s hg)
      rw [split _ a Y ha, ← show alt (fun t => diff a F t * G (insert a t)) Y +
          alt (fun t => F t * diff a G t) Y = 0 by rw [first, second, add_zero]]
      unfold alt diff
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro t _
      ring
  intro r s Y F G hrs hf hg
  exact main Y r s F G (by omega) (fun x hx h => hf x hx (by omega))
    (fun x hx h => hg x hx (by omega))
