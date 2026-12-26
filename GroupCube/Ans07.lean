import GroupCube.Ch07

-- 『群論入門　回して、戻して、数える』第7章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 7.4 の答え
theorem sign_faceU :
    Perm.sign faceU.cp = -1 ∧
    Perm.sign faceU.ep = -1 := by
  decide +kernel
end Ans4
