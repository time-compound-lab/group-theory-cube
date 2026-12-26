import GroupCube.Ch09

-- 『群論入門　回して、戻して、数える』第9章の練習の解答（本の原稿から書き出したもの）
open Equiv Move

namespace Ans4
-- 練習 9.4 の答え
theorem inj_of_ker {G L : Type*} [Group G] [Group L]
    (f : G →* L) (h : ∀ g, f g = 1 → g = 1)
    (s r : G) (e : f s = f r) : s = r := by
  have h2 : f (s⁻¹ * r) = 1 := by
    rw [map_mul, map_inv, inv_mul_eq_one, e]
  exact inv_mul_eq_one.1 (h _ h2)
end Ans4
