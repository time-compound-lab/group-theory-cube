import GroupCube.Ch08

-- 『群論入門　回して、戻して、数える』第8章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 8.4 の答え
theorem flips_turn (s : Cube) :
    flips (s * faceF) = flips s := by
  have h : flips faceF = 0 := by decide +kernel
  rw [flips_mul, h, add_zero]
end Ans4
