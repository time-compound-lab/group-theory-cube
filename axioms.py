"""本の定理と定義の全部について、使っている公理を調べる。

先に lake exe cache get と lake build を済ませてから、このフォルダーで
    python3 axioms.py
sorry の印（sorryAx）や、自分で足した公理が一つでもあれば、名前を挙げて知らせます。
"""
import glob
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN = {"propext", "Quot.sound", "Classical.choice"}
ASK = """
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  for (n, _) in env.constants.map₁.toList do
    if let some i := env.getModuleIdxFor? n then
      let m := env.header.moduleNames[i.toNat]!
      if m.getRoot == `GroupCube && !n.isInternal then
        let ax ← liftCoreM (collectAxioms n)
        logInfo m!"AX {n} {ax.toList}"
"""


def main():
    names = sorted(os.path.basename(p)[:-5] for p in
                   glob.glob(os.path.join(HERE, "GroupCube", "*.lean")))
    src = "".join(f"import GroupCube.{n}\n" for n in names) + ASK
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "Axioms.lean")
        with open(path, "w", encoding="utf-8") as f:
            f.write(src)
        r = subprocess.run(["lake", "env", "lean", path], cwd=HERE,
                           capture_output=True, text=True,
                           encoding="utf-8")
    text = re.sub(r"\s+", " ", r.stdout)
    found = re.findall(r"AX (\S+) \[(.*?)\]", text)
    if r.returncode or not found:
        sys.exit("調べられません。先に lake build をしてください。\n"
                 + (r.stdout + r.stderr)[:2000])
    bad = 0
    for name, ax in found:
        more = {a.strip() for a in ax.split(",") if a.strip()} - KNOWN
        if more:
            bad += 1
            print("✖", name, "：", "、".join(sorted(more)))
    print(f"{len(found)} 個の定理と定義を調べました。",
          f"見慣れない公理を使うもの {bad} 個" if bad
          else "公理は、いつもの三つだけです。")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
