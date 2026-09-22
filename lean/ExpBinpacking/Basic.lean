import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic

/-!
# Exact algebra of the mover-problem policy threshold

Kernel-checks the exact algebraic core of the corrected note
*Stochastic Bin Packing with Travel Costs: The Exact Policy Threshold and Why
Convex-Order Monotonicity Fails*.

Formalised: `φ(D) < 0 ↔ D > D*` for `φ(D) = -k·D·Δη + b` and `D* = b/(k·Δη)`;
antitonicity of `D* = c/Δη` in `Δη`; positivity of `D*`; and the overhead
identity `η_s a_s - η_t a_t = (μ/V)(a_s/u_s - a_t/u_t)`.

**Not** formalised (not claimed): the probabilistic limit theorems and the
convex-order statements.
-/

namespace ExpBinpacking
noncomputable section

/-- Policy-difference rate `φ(D) = -k·D·Δη + b`. -/
def phi (k deta b D : ℝ) : ℝ := -k * D * deta + b

/-- `φ(D) < 0` (stacking optimal) iff `D` exceeds `D* = b/(k·Δη)`,
for `k > 0`, `Δη > 0`. -/
theorem threshold_iff (k deta b D : ℝ) (hk : 0 < k) (hd : 0 < deta) :
    phi k deta b D < 0 ↔ b / (k * deta) < D := by
  have hpos : 0 < k * deta := mul_pos hk hd
  have hid : k * D * deta = D * (k * deta) := by ring
  unfold phi
  rw [div_lt_iff₀ hpos]
  constructor <;> intro h <;> linarith [h, hid]

/-- `D* = b/(k·Δη)` is exactly the zero of `φ`. -/
theorem phi_zero (k deta b : ℝ) (hk : k ≠ 0) (hd : deta ≠ 0) :
    phi k deta b (b / (k * deta)) = 0 := by
  unfold phi
  field_simp
  try ring

/-- `φ` is strictly decreasing in `D` (`k, Δη > 0`). -/
theorem phi_strictAnti (k deta b : ℝ) (hk : 0 < k) (hd : 0 < deta) :
    StrictAnti (phi k deta b) := by
  intro D1 D2 h
  unfold phi
  nlinarith [mul_pos hk hd]

/-- `D* = c/Δη > 0` when `c > 0` and `Δη > 0`. -/
theorem dstar_pos (c de : ℝ) (hc : 0 < c) (hd : 0 < de) : 0 < c / de :=
  div_pos hc hd

/-- `D* = c/Δη` is antitone in `Δη` (`c > 0`). Corrected direction. -/
theorem dstar_antitone (c deF deG : ℝ) (hc : 0 < c) (hF : 0 < deF)
    (h : deF ≤ deG) : c / deG ≤ c / deF := by
  have hG : 0 < deG := lt_of_lt_of_le hF h
  have hle : deG⁻¹ ≤ deF⁻¹ := inv_anti₀ hF h
  calc c / deG = c * deG⁻¹ := by rw [div_eq_mul_inv]
    _ ≤ c * deF⁻¹ := mul_le_mul_of_nonneg_left hle (le_of_lt hc)
    _ = c / deF := by rw [div_eq_mul_inv]

/-- Overhead identity: `η_s a_s - η_t a_t = (μ/V)(a_s/u_s - a_t/u_t)`,
with `η_m = μ/(u_m V)`. -/
theorem overhead_identity (mu V as_ us at_ ut : ℝ)
    (hV : V ≠ 0) (hus : us ≠ 0) (hut : ut ≠ 0) :
    mu / (us * V) * as_ - mu / (ut * V) * at_
      = mu / V * (as_ / us - at_ / ut) := by
  field_simp
  try ring

end
end ExpBinpacking
