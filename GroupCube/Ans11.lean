import GroupCube.Ch11

-- 『群論入門　回して、戻して、数える』第11章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 11.4 の答え
theorem twist_five :
    run [U', F2, R', D, R, F, D, F', U,
      F, D', F', R', D', R, U', F2, U] =
      ⟨1, Pi.single 5 1 - Pi.single 0 1, 1, 0⟩ := by
  decide +kernel
end Ans4
