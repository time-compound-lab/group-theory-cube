import GroupCube.Ch03

-- 『群論入門　回して、戻して、数える』第4章（本の原稿から書き出したもの）
open Equiv Move

-- 試す
#check @orderOf_dvd_iff_pow_eq_one

-- 続き：undo_ruf の下に貼る
theorem ru_105 : run [R, U] ^ 105 = 1 := by
  decide +kernel

theorem ru_not :
    run [R, U] ^ 35 ≠ 1 ∧ run [R, U] ^ 21 ≠ 1 ∧
    run [R, U] ^ 15 ≠ 1 := by
  decide +kernel

-- 続き：ru_not の下に貼る
theorem order_ru : orderOf (run [R, U]) = 105 := by
  have hd : orderOf (run [R, U]) ∣ 105 :=
    orderOf_dvd_of_pow_eq_one ru_105
  have h35 : ¬ orderOf (run [R, U]) ∣ 35 := fun h =>
    ru_not.1 (orderOf_dvd_iff_pow_eq_one.1 h)
  have h21 : ¬ orderOf (run [R, U]) ∣ 21 := fun h =>
    ru_not.2.1 (orderOf_dvd_iff_pow_eq_one.1 h)
  have h15 : ¬ orderOf (run [R, U]) ∣ 15 := fun h =>
    ru_not.2.2 (orderOf_dvd_iff_pow_eq_one.1 h)
  generalize orderOf (run [R, U]) = d at * -- ①
  have hm : d ∈ Nat.divisors 105 := by simp [hd]
  have hall : ∀ e ∈ Nat.divisors 105, ¬ e ∣ 35 →
      ¬ e ∣ 21 → ¬ e ∣ 15 → e = 105 := by decide
  exact hall d hm h35 h21 h15
