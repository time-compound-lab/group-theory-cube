import GroupCube.Ch10

-- 『群論入門　回して、戻して、数える』第10章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 10.4 の答え
theorem comm_ud : run [U, D, U', D'] = 1 := by
  decide +kernel
end Ans4
