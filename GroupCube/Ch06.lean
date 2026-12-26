import GroupCube.Ch05

-- 『群論入門　回して、戻して、数える』第6章（本の原稿から書き出したもの）
open Equiv Move

-- 続き：mem_H_iff の下に貼る
theorem coset_inj {G : Type*} [Group G]
    (K : Subgroup G) (s : G) :
    Function.Injective
      (fun k : K => s * (k : G)) := by
  intro h k e -- ①
  have e2 : (h : G) = k := mul_left_cancel e
  exact Subtype.ext e2

theorem same_box {G : Type*} [Group G]
    (K : Subgroup G) (s r h k : G)
    (hh : h ∈ K) (hk : k ∈ K) (e : s * h = r * k) :
    s⁻¹ * r ∈ K := by
  have e2 : s⁻¹ * r = h * k⁻¹ := by
    rw [inv_mul_eq_iff_eq_mul, ← mul_assoc, e,
      mul_inv_cancel_right]
  rw [e2] -- ②
  exact K.mul_mem hh (K.inv_mem hk)

-- 続き：same_box の下に貼る
def cubeEquiv : Cube ≃
    Perm (Fin 8) × (Fin 8 → ZMod 3) ×
    Perm (Fin 12) × (Fin 12 → ZMod 2) where
  toFun s := (s.cp, s.co, s.ep, s.eo)
  invFun t := ⟨t.1, t.2.1, t.2.2.1, t.2.2.2⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem card_cube :
    Nat.card Cube = 519024039293878272000 := by
  rw [Nat.card_congr cubeEquiv]
  simp [Nat.card_eq_fintype_card, Fintype.card_perm,
    Nat.factorial]

instance : Finite Cube :=
  Finite.of_equiv _ cubeEquiv.symm

-- 続き：Finite Cube の登録 の下に貼る
theorem lagrange (K : Subgroup Cube) :
    Nat.card K * K.index = Nat.card Cube :=
  K.card_mul_index

theorem no_order_13 (s : Cube) : orderOf s ≠ 13 := by
  intro h
  have hd : orderOf s ∣ Nat.card Cube :=
    orderOf_dvd_natCard s
  rw [h, card_cube] at hd -- ①
  revert hd
  decide +kernel
