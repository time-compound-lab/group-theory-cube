import GroupCube.Ch09

-- 『群論入門　回して、戻して、数える』第10章（本の原稿から書き出したもの）
open Equiv Move

-- 続き：suspects の下に貼る
theorem no_overlap {α : Type*} (a b : Perm α)
    (h : ∀ i, a i = i ∨ b i = i) :
    a * b * a⁻¹ * b⁻¹ = 1 := by
  have hd : a * b = b * a := Perm.Disjoint.commute h
  rw [hd, mul_inv_cancel_right, mul_inv_cancel]

-- 続き：no_overlap の下に貼る
theorem stay {α : Type*} (a b : Perm α) (x : α)
    (h : ∀ i, a i ≠ i → b i ≠ i → i = x)
    (ha : a x ≠ x) : b (a x) = a x := by
  by_contra hb -- ①
  have h2 : a (a x) ≠ a x :=
    fun e => ha (a.injective e)
  exact ha (h (a x) h2 hb)

-- 続き：stay の下に貼る
theorem one_overlap {α : Type*} (a b : Perm α) (x : α)
    (h : ∀ i, a i ≠ i → b i ≠ i → i = x)
    (ha : a x ≠ x) (hb : b x ≠ x) :
    (a * b * a⁻¹ * b⁻¹) (a x) = b x := by
  have h1 : b⁻¹ (a x) = a x := by
    rw [Perm.inv_eq_iff_eq, stay a b x h ha]
  have h2 : a (b x) = b x :=
    stay b a x (fun i p q => h i q p) hb
  calc a (b (a⁻¹ (b⁻¹ (a x))))
      = a (b (a⁻¹ (a x))) := by rw [h1]
    _ = a (b x) := by simp
    _ = b x := h2

-- 続き：one_overlap の下に貼る
def coreC : Cube :=
  run [R, U', L', U, R', U', L, U]

theorem coreC_eq : coreC =
    ⟨c[0, 2, 3], ![1, 0, 1, 1, 0, 0, 0, 0],
      1, 0⟩ := by
  decide +kernel

-- 続き：coreC_eq の下に貼る
def coreE : Cube := run [R, L', U2, R', L, F2]

theorem coreE_eq : coreE = ⟨1, 0, c[0, 8, 2], 0⟩ := by
  decide +kernel

-- 続き：coreE_eq の下に貼る
def twX : Cube := run [R', D, R, F, D, F']
def coreT : Cube :=
  twX * run [U] * twX⁻¹ * run [U']
def flY : Cube := run [F, U, D', L2, U2, D2, R]
def coreF : Cube :=
  flY * run [U] * flY⁻¹ * run [U']

theorem coreT_eq : coreT =
    ⟨1, ![1, 0, 0, 2, 0, 0, 0, 0], 1, 0⟩ := by
  decide +kernel

theorem coreF_eq : coreF =
    ⟨1, 0, 1, Pi.single 0 1 + Pi.single 3 1⟩ := by
  decide +kernel
