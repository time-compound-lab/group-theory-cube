"""第14章の実験：右の面 R の表をわざと書き間違え、どの定理が落ちるかを見る。

使い方: python wrong_table.py   （本の枠を全部つないで、表だけを差し替えて Lean に掛ける）
"""
import lean_blocks as lb

WRONG = {
    "R のひねりの 1 と 2 を取り違える":
        ("![2, 0, 0, 1, 1, 0, 0, 2]", "![1, 0, 0, 2, 2, 0, 0, 1]"),
    "R の辺の輪の順を取り違える":
        ("c[3, 4, 11, 7]", "c[3, 4, 7, 11]"),
    "R のひねりを一つだけ書き間違える":
        ("![2, 0, 0, 1, 1, 0, 0, 2]", "![2, 0, 0, 1, 1, 0, 0, 1]"),
}


def screen():
    """第3章から最後までの、「新しい画面」と「続き」の枠をつないだもの"""
    blocks = lb.collect()
    lb.build(blocks)
    return [b for b in blocks if b.kind in ("新しい画面", "続き")][-1].all


def failed(src):
    """エラーの出た行をたどって、落ちた定理の名前を順に返す"""
    lines, out = src.split("\n"), []
    for n, sev, _ in lb.lean(src):
        if sev != "error":
            continue
        k = n - 1
        while k >= 0 and not lb.DECL.match(lines[k]):
            k -= 1
        name = lb.DECL.match(lines[k]).group(1)
        if name not in out:
            out.append(name)
    return out


if __name__ == "__main__":
    src = screen()
    print("正しい表：", failed(src) or "全部通る")
    for title, (a, b) in WRONG.items():
        assert src.count(a) == 1, title
        print(title + "：")
        print("  " + "、".join(failed(src.replace(a, b))))
