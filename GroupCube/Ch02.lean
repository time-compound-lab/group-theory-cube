import Mathlib
open Equiv

-- 『群論入門　回して、戻して、数える』第2章（本の原稿から書き出したもの）
namespace Ch02

def p : Perm (Fin 4) := c[0, 1, 2]
def q : Perm (Fin 4) := c[0, 3]

#eval p * q
#eval q * p

-- 続き：q の下に貼る
theorem mul_rule (a b : Perm (Fin 4)) (i : Fin 4) :
    (a * b) i = a (b i) := rfl

theorem p_q_differ : p * q ≠ q * p := by
  decide

-- 続き：p_q_differ の下に貼る
theorem same_seat (a : Perm (Fin 4)) (i j : Fin 4)
    (h : a i = a j) : i = j := by
  have h2 : a⁻¹ (a i) = a⁻¹ (a j) := by rw [h] -- ①
  simpa using h2

-- 続き：same_seat の下に貼る
def upC : Perm (Fin 8) := c[0, 3, 2, 1]
def downC : Perm (Fin 8) := c[4, 5, 6, 7]
def rightC : Perm (Fin 8) := c[0, 4, 7, 3]

theorem up_down : upC * downC = downC * upC := by
  decide

theorem up_right : upC * rightC ≠ rightC * upC := by
  decide

end Ch02
