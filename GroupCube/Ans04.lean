import GroupCube.Ch04

-- 『群論入門　回して、戻して、数える』第4章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 4.4 の答え
theorem order_comm :
    run [R, U, R', U'] ^ 6 = 1 ∧
    run [R, U, R', U'] ^ 3 ≠ 1 ∧
    run [R, U, R', U'] ^ 2 ≠ 1 := by
  decide +kernel
end Ans4
