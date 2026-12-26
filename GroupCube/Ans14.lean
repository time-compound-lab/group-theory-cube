import GroupCube.Ch14

-- 『群論入門　回して、戻して、数える』第14章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans3
-- 練習 14.3 の答え
theorem summary :
    H = label.ker ∧ H.index = 12 ∧
    Nat.card H = 43252003274489856000 :=
  ⟨H_eq, index_H, card_H⟩
end Ans3
