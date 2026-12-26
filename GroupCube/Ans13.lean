import GroupCube.Ch13

-- 『群論入門　回して、戻して、数える』第13章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 13.4 の答え
theorem no_subgroup_13 (K : Subgroup H) :
    Nat.card K ≠ 13 := by
  intro h
  have hd := K.card_subgroup_dvd_card
  rw [h, card_H] at hd
  revert hd
  decide +kernel
end Ans4
