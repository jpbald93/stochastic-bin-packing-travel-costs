import ExpBinpacking

/-! Satisfiability certificates (outside the library; not imported by it).
For every theorem with hypotheses: a Lean-checked example showing those hypotheses can all be met
simultaneously by concrete values. Theorems whose conclusion is `False` assert that their hypotheses
are jointly impossible; for those we certify that every hypothesis but the last is satisfiable,
so the impossibility is not caused by a trivially inconsistent subset. -/

set_option linter.unusedVariables false
set_option linter.unnecessarySeqFocus false
set_option linter.style.longLine false

-- hypotheses of ExpBinpacking.threshold_iff are satisfiable
example : ∃ (k deta b D : ℝ) (hk : 0 < k) (hd : 0 < deta), True :=
  ⟨1, 1, 1, 1, by norm_num, by norm_num, trivial⟩

-- hypotheses of ExpBinpacking.phi_zero are satisfiable
example : ∃ (k deta b : ℝ) (hk : k ≠ 0) (hd : deta ≠ 0), True :=
  ⟨1, 1, 1, by norm_num, by norm_num, trivial⟩

-- hypotheses of ExpBinpacking.phi_strictAnti are satisfiable
example : ∃ (k deta b : ℝ) (hk : 0 < k) (hd : 0 < deta), True :=
  ⟨1, 1, 1, by norm_num, by norm_num, trivial⟩

-- hypotheses of ExpBinpacking.dstar_pos are satisfiable
example : ∃ (c de : ℝ) (hc : 0 < c) (hd : 0 < de), True :=
  ⟨1, 1, by norm_num, by norm_num, trivial⟩

-- hypotheses of ExpBinpacking.dstar_antitone are satisfiable
example : ∃ (c deF deG : ℝ) (hc : 0 < c) (hF : 0 < deF) (h : deF ≤ deG), True :=
  ⟨1, 1, 1, by norm_num, by norm_num, le_rfl, trivial⟩

-- hypotheses of ExpBinpacking.overhead_identity are satisfiable
example : ∃ (mu V as_ us at_ ut : ℝ) (hV : V ≠ 0) (hus : us ≠ 0) (hut : ut ≠ 0), True :=
  ⟨1, 1, 1, 1, 1, 1, by norm_num, by norm_num, by norm_num, trivial⟩
