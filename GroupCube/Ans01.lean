import GroupCube.Ch01

-- 『群論入門　回して、戻して、数える』第1章の練習の解答（本の原稿から書き出したもの）
open Nat
open Ch01

namespace Ans3
-- 練習 1.3 の答え
theorem small_puzzle : 2 ! * 3 ^ 2 = 18 := by
  decide +kernel
end Ans3
