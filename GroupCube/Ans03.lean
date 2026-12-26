import GroupCube.Ch03

-- 『群論入門　回して、戻して、数える』第3章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans3
-- 練習 3.3 の答え
theorem cancel_left {G : Type*} [Group G] (a x y : G)
    (h : a * x = a * y) : x = y := by
  calc x = a⁻¹ * (a * x) :=
        (inv_mul_cancel_left a x).symm
    _ = a⁻¹ * (a * y) := by rw [h]
    _ = y := inv_mul_cancel_left a y
end Ans3
