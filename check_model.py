"""面の表（cube.py）が、本物の立体と合っているかを確かめる。

54 枚のシールを空間の点（位置と、向いている方向）として置き、面を回すときは、その面の段にあるシールを、
外から見て時計回りに 90 度、本当に回す。表の計算と一枚ずつ見比べる。表は一切使わずに位置を決めるので、
表の書き間違いがあれば必ず食い違う。使い方: python check_model.py
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cube import CORNERS, EDGES, FACE, SOLVED, mul

AXIS = {"U": (0, 0, 1), "D": (0, 0, -1), "F": (0, -1, 0),
        "B": (0, 1, 0), "R": (1, 0, 0), "L": (-1, 0, 0)}
NAME = {v: k for k, v in AXIS.items()}


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def spin(face, v):
    """面 face を外から見て時計回りに 90 度回したとき、v の行き先"""
    n, k = AXIS[face], dot(AXIS[face], v)
    w = cross(v, n)          # n に垂直な分は、時計回りに 90 度
    return tuple(k * a + b for a, b in zip(n, w))


def place(name):
    return tuple(map(sum, zip(*(AXIS[c] for c in name))))


def solid():
    """{(位置, 向き): 完成のときの面の文字}"""
    return {(place(n), AXIS[f]): f for n in CORNERS + EDGES for f in n}


def turn(state, face):
    return {(spin(face, p), spin(face, d)) if dot(p, AXIS[face]) == 1
            else (p, d): c for (p, d), c in state.items()}


def clockwise(name):
    """角の三つの面を、上か下の面から時計回り（外から見て）に並べる"""
    a, b, c = name
    out = place(name)
    # 外から見て a → b が時計回りなら、(a×b) は外と逆を向く
    return name if dot(cross(AXIS[a], AXIS[b]), out) < 0 else a + c + b


def from_table(s):
    """表の状態を、シールの並びに直す"""
    out = {}
    for i, n in enumerate(CORNERS):
        seat, piece = clockwise(n), clockwise(CORNERS[s.cp[i]])
        for k in range(3):
            out[place(n), AXIS[seat[(k + s.co[i]) % 3]]] = piece[k]
    for i, n in enumerate(EDGES):
        piece = EDGES[s.ep[i]]
        for k in range(2):
            out[place(n), AXIS[n[(k + s.eo[i]) % 2]]] = piece[k]
    return out


def main():
    random.seed(1)
    table, real = SOLVED, solid()
    assert from_table(table) == real
    for f in "UDLRFB":
        assert from_table(FACE[f]) == turn(solid(), f), f
    for n in range(300):
        f = random.choice("UDLRFB")
        table, real = mul(table, FACE[f]), turn(real, f)
        assert from_table(table) == real, (n, f)
    print("六つの面の表と、でたらめな 300 手が、立体を回した結果と一枚残らず一致")


if __name__ == "__main__":
    main()
