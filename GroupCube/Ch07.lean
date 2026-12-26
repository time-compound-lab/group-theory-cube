import GroupCube.Ch06

-- 『群論入門　回して、戻して、数える』第7章（本の原稿から書き出したもの）
open Equiv Move

-- 続き：no_order_13 の下に貼る
def parity : Cube →* ℤˣ where
  toFun s := Perm.sign s.cp * Perm.sign s.ep
  map_one' := by simp
  map_mul' s m := by
    calc Perm.sign (s.cp * m.cp) *
          Perm.sign (s.ep * m.ep)
        = (Perm.sign s.cp * Perm.sign m.cp) *
          (Perm.sign s.ep * Perm.sign m.ep) := by
          rw [map_mul, map_mul]
      _ = (Perm.sign s.cp * Perm.sign s.ep) *
          (Perm.sign m.cp * Perm.sign m.ep) :=
          mul_mul_mul_comm _ _ _ _

-- 続き：parity の下に貼る
theorem parity_H : H ≤ parity.ker := by
  rw [H, Subgroup.closure_le] -- ①
  rintro s (rfl | rfl | rfl | rfl | rfl | rfl) <;>
    (show parity _ = 1
     decide +kernel)

-- 続き：parity_H の下に貼る
theorem swap_not_H :
    (⟨1, 0, swap 0 1, 0⟩ : Cube) ∉ H := by
  intro h
  have h2 := parity_H h
  revert h2
  show ¬ parity _ = 1
  decide +kernel
