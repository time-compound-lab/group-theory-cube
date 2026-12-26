import GroupCube.Ch05

-- 『群論入門　回して、戻して、数える』第5章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 5.4 の答え
theorem superflip_mem :
    run [U, R2, F, B, R, B2, R, U2, L, B2, R, U', D',
      R2, F, R', L, B2, U2, F2] ∈ H :=
  run_mem _
end Ans4
