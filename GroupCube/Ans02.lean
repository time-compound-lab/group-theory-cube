import GroupCube.Ch02

-- 『群論入門　回して、戻して、数える』第2章の練習の解答（本の原稿から書き出したもの）
open Equiv
open Ch02

namespace Ans3
-- 練習 2.3 の答え
theorem back_cycle :
    (c[0, 1, 2] : Perm (Fin 4))⁻¹ = c[0, 2, 1] := by
  decide
end Ans3
