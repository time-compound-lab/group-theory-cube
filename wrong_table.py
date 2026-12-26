"""第14章の実験：右の面 R の表をわざと書き間違え、どの定理が落ちるかを見る。

先に lake exe cache get を済ませてから、このフォルダーで
    python3 wrong_table.py
本の枠を全部つないだ web/Ch13.lean を写し、表だけを差し替えて Lean に掛けます。
元のファイルは変わりません。1 回に十数秒から数十秒、全部で 4 回かかります。
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TWIST, EDGE = "![2, 0, 0, 1, 1, 0, 0, 2]", "c[3, 4, 11, 7]"
WRONG = {
    "R のひねりの 1 と 2 を取り違える":
        (TWIST, "![1, 0, 0, 2, 2, 0, 0, 1]"),
    "R の辺の輪の順を取り違える":
        (EDGE, "c[3, 4, 7, 11]"),
    "R のひねりを一つだけ書き間違える":
        (TWIST, "![2, 0, 0, 1, 1, 0, 0, 1]"),
}
DECL = re.compile(r"(?:@\[[^\]]*\]\s*)?(?:noncomputable )?"
                  r"(?:theorem|def|abbrev|structure|inductive|instance)"
                  r"\s+([A-Za-z_][\w.']*)")


def failed(src):
    """src を Lean に掛け、エラーの出た定理の名前を順に返す"""
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "Try.lean")
        with open(path, "w", encoding="utf-8") as f:
            f.write(src)
        r = subprocess.run(["lake", "env", "lean", path], cwd=HERE,
                           capture_output=True, text=True,
                           encoding="utf-8")
    lines, out = src.split("\n"), []
    for n in re.findall(r"Try\.lean:(\d+):\d+: error", r.stdout):
        k = int(n) - 1
        while k > 0 and not DECL.match(lines[k]):
            k -= 1
        m = DECL.match(lines[k])
        name = m.group(1) if m else lines[int(n) - 1]
        if name not in out:
            out.append(name)
    if r.returncode and not out:
        sys.exit("Lean が動きません：\n" + r.stdout + r.stderr)
    return out


if __name__ == "__main__":
    with open(os.path.join(HERE, "web", "Ch13.lean"),
              encoding="utf-8") as f:
        book = f.read()
    bad = failed(book)
    print("正しい表：", "、".join(bad) or "全部通る", flush=True)
    for title, (a, b) in WRONG.items():
        assert book.count(a) == 1, title
        print(title + "：")
        print("  " + "、".join(failed(book.replace(a, b))), flush=True)
