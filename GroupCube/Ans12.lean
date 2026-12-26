import GroupCube.Ch12

-- 『群論入門　回して、戻して、数える』第12章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 12.4 の答え
theorem solvable (s : Cube) (h : label s = 1) :
    ∃ w, run w = s := by
  rw [← mem_H_iff, H_eq]
  exact h
end Ans4
