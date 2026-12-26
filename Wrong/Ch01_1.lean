import GroupCube.Ch01

-- 『群論入門　回して、戻して、数える』第1章　わざと間違える（本の原稿から書き出したもの）
open Nat
open Ch01

-- わざと間違える
example : 8 ! * 3 ^ 8 * 12 ! * 2 ^ 12
    = 10 * 43252003274489856000 := by
  decide +kernel
