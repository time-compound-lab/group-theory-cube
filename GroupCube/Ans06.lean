import GroupCube.Ch06

-- 『群論入門　回して、戻して、数える』第6章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 6.4 の答え
theorem no_order_17 (s : Cube) : orderOf s ≠ 17 := by
  intro h
  have hd : orderOf s ∣ Nat.card Cube :=
    orderOf_dvd_natCard s
  rw [h, card_cube] at hd
  revert hd
  decide +kernel
end Ans4
