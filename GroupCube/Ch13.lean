import GroupCube.Ch12

-- 『群論入門　回して、戻して、数える』第13章（本の原稿から書き出したもの）
open Equiv Move

-- 続き：culprit の下に貼る
theorem index_H : H.index = 12 := by
  rw [H_eq, index_ker]

theorem card_H :
    Nat.card H = 43252003274489856000 := by
  have h := lagrange H -- ①
  rw [index_H, card_cube] at h
  omega

theorem chance :
    (Nat.card H : ℚ) / Nat.card Cube = 1 / 12 := by
  rw [card_H, card_cube]
  norm_num

-- 続き：chance の下に貼る
theorem sixteen_short :
    1 + ∑ i ∈ Finset.range 16, 18 * 15 ^ i
      < 43252003274489856000 := by
  decide +kernel
