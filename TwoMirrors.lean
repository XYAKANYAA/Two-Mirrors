import Mathlib

namespace TwoMirrors
noncomputable section
def A (x : ℝ) := 1 - x
def B (x : ℝ) := -1 / x
def phi : ℝ := (1 + Real.sqrt 5) / 2

theorem projector (x : ℝ) : A (B x) = 1 + 1 / x := by
  unfold A B
  rw [neg_div, sub_neg_eq_add]

theorem reverse (x : ℝ) (h : x ≠ 1) : B (A x) = 1 / (x - 1) := by
  unfold A B
  field_simp [sub_ne_zero.mpr h, sub_ne_zero.mpr (Ne.symm h)]
  <;> ring

theorem gap (x : ℝ) (hx : x ≠ 0) :
    B x - A x = 0 ↔ x = phi ∨ x = 1 - phi := by
  have sq : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have eq : x * (B x - A x) = (x - phi) * (x - (1 - phi)) := by
    rw [mul_sub, show x * B x = -1 by unfold B; field_simp]
    unfold A phi
    nlinarith only [sq]
  calc
    _ ↔ x * (B x - A x) = 0 := by rw [mul_eq_zero, or_iff_right hx]
    _ ↔ (x - phi) * (x - (1 - phi)) = 0 := by rw [eq]
    _ ↔ _ := by rw [mul_eq_zero, sub_eq_zero, sub_eq_zero]

end
end TwoMirrors
#print axioms TwoMirrors.projector
#print axioms TwoMirrors.reverse
#print axioms TwoMirrors.gap
