import Mathlib

-- 『群論入門　回して、戻して、数える』第1章の終わりまで（本の原稿から書き出したもの）
open Nat

#eval 8 ! * 3 ^ 8 * 12 ! * 2 ^ 12

-- 続き：上の枠の下に貼る
theorem count_all : 8 ! * 3 ^ 8 * 12 ! * 2 ^ 12
    = 12 * 43252003274489856000 := by
  decide +kernel

