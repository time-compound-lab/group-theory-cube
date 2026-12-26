"""原稿の ```lean の枠を全部 Lean にかけ、直後の ```text（Lean の返事）と照らす。

枠の 1 行目で、読者がどこに貼るかを決める（読者の手順と同じ順に組む）：
  -- 新しい画面             … 画面を空にして貼る
  -- 続き：X の下に貼る      … いまの画面の下に足す（X は自動で書く）
  -- 試す                   … いまの画面の下に貼り、見たら消す
  -- わざと間違える          … 同じ。エラーが出なければ失敗
  -- 練習 N.M                … 同じ。sorry のある問題。sorry 以外のエラーがあれば失敗
  -- 練習 N.M の答え          … 付録。問題を出した時点の画面の下に貼る
  -- 読むだけ                … 画面の中にある定義の抜き書き（1 行ずつ照らす）
  import Mathlib            … 単独の画面
行末の `-- ①` は「この時点のゴールを見る」印。trace_state を差し込んで取り出す。

使い方:
  python lean_blocks.py              検査（食い違いがあれば終わりの番号 1）
  python lean_blocks.py --fill       @@（全部）・@@2（2 番目の返事）・@@①（その印のゴール）を本物の返事に書き換え、
                                     「続き」の名前と「打ち方：」の行も作り直す
  python lean_blocks.py --show 08    章 08 の返事を全部見せる
"""
import glob, hashlib, json, os, re, subprocess, sys, threading, unicodedata
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
PKG = os.path.join(PROJ, "..", "lean_proofs_vol1", "code", "Jimei", ".lake", "packages")
VERSION = open(os.path.join(HERE, "lean-toolchain")).read().strip().split(":")[1]
CACHE = os.path.expanduser("~/.cache/group_theory_cube")
WIDTH = 54
MARK = "①②③④⑤⑥⑦⑧⑨"
KEYS = {
    "→": r"\to", "←": r"\l", "↔": r"\iff", "∀": r"\forall", "∃": r"\ex", "¬": r"\not", "∧": r"\and", "∨": r"\or",
    "⟨": r"\<", "⟩": r"\>", "·": r"\.", "ℕ": r"\N", "≤": r"\le", "≥": r"\ge", "≠": r"\ne", "∣": r"\mid",
    "↦": r"\mapsto", "α": r"\a", "β": r"\b", "γ": r"\g", "δ": r"\delta", "η": r"\eta", "ε": r"\e", "σ": r"\sigma", "τ": r"\tau",
    "φ": r"\phi", "ψ": r"\psi", "θ": r"\theta", "λ": r"\la", "∘": r"\o", "×": r"\times", "≃": r"\simeq", "≅": r"\iso",
    "⟶": r"\hom", "≫": r"\gg", "𝟙": r"\b1", "⥤": r"\func", "⋙": r"\ggg", "⊣": r"\dashv", "ᵒᵖ": r"\op", "⊢": r"\vdash",
    "₀": r"\0", "₁": r"\1", "₂": r"\2", "₃": r"\3", "⟹": r"\==>", "▸": r"\t", "⁻¹": r"\-1", "⊚": r"\oo", "∈": r"\in",
    "↾": r"\upr", "≪": r"\ll", "ℤ": r"\Z", "ℚ": r"\Q", "μ": r"\mu", "≌": r"\backcong", "𝟭": r"\sb1", "⊕": r"\oplus", "≈": r"\~~", "≌": r"\backcong", "⨯": r"\X", "Π": r"\Pi", "⧸": r"\quot", "∏": r"\prod", "∑": r"\sum", "⁅": r"\liel", "⁆": r"\lier", "•": r"\bu", "≺": r"\prec", "ρ": r"\rho", "∉": r"\notin", "⊤": r"\top", "⊥": r"\bot", "⊓": r"\inf", "↥": r"\u-|", "Σ": r"\Sigma", "≡": r"\==", "⁻": r"\^-", "ˣ": r"\^x",
}


ENV = dict(os.environ, LEAN_PATH=":".join(sorted(glob.glob(os.path.join(PKG, "*", ".lake/build/lib/lean"))) + [CACHE]))
LEAN = [os.path.expanduser("~/.elan/bin/lean"), "+" + VERSION]
LOCK = threading.Lock()


def module(text: str) -> str:
    """前の章までの画面を一度だけ組んで（.olean）、読み込むだけにする。返すのは、枠の前に置く数行"""
    if not text.strip():
        return ""
    os.makedirs(CACHE, exist_ok=True)
    name = "P" + hashlib.sha1((VERSION + text).encode()).hexdigest()[:16]
    with LOCK:
        if not os.path.exists(f"{CACHE}/{name}.olean"):
            open(f"{CACHE}/{name}.lean", "w").write(text)
            r = subprocess.run(LEAN + ["-o", f"{CACHE}/{name}.olean", f"{CACHE}/{name}.lean"], capture_output=True, text=True, env=ENV, cwd=CACHE)
            if r.returncode:
                sys.exit("前の章までの画面が通りません：\n" + r.stdout[:3000] + r.stderr[-500:])
    opens = dict.fromkeys(w for l in re.findall(r"^open ([^\n]+)$", text, re.M) if " in" not in l for w in l.split())
    return f"import {name}\n" + (f"open {' '.join(opens)}\n" if opens else "")


def lean(src: str) -> list:
    """Lean にかけ、[(行, 深刻さ, 文)] を返す。同じ中身は覚えておく"""
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1((VERSION + str(WIDTH) + src).encode()).hexdigest()
    f = os.path.join(CACHE, key + ".json")
    if not os.path.exists(f):
        p = os.path.join(CACHE, key + ".lean")
        open(p, "w").write(src)
        r = subprocess.run(LEAN + ["--json", f"-Dformat.width={WIDTH}", p], capture_output=True, text=True, env=ENV, cwd=CACHE)
        out = []
        for l in r.stdout.splitlines():
            try:
                d = json.loads(l)
            except ValueError:
                continue
            out.append([d["pos"]["line"], d["severity"], d["data"].rstrip()])
        if r.returncode and not out:
            sys.exit("Lean が動きません：" + r.stderr[-500:])
        os.remove(p)
        json.dump(out, open(f, "w"), ensure_ascii=False)
    return json.load(open(f))


def ind(s):
    return len(s) - len(s.lstrip(" "))


def block_indent(src, i):
    """i 行目が入っているタクティクの並びの、字下げの深さ"""
    if src[i].lstrip().startswith("· "):
        return ind(src[i]) + 2
    for p in range(i - 1, -1, -1):
        bare = re.sub(r"\s*--.*", "", src[p])
        if not bare.strip():
            continue
        if re.search(r"(\bby|=>)$", bare) and ind(src[p + 1]) <= ind(src[i]):
            return ind(src[p + 1])
        if bare.lstrip().startswith("· ") and ind(src[p]) + 2 <= ind(src[i]):
            return ind(src[p]) + 2
    return ind(src[i])


def instrument(code: str):
    """印の行の後ろに trace_state を差し込む。返すのは（コード, {差し込んだ行（枠の中の 1 からの番号）: 印}）"""
    src, out, marks = code.rstrip("\n").split("\n"), [], {}
    for i, s in enumerate(src):
        out.append(s)
        m = re.search(rf"-- ([{MARK}])\s*$", s)
        if m:
            body = s[:m.start()].rstrip()
            if re.search(r"(\bby|=>)$", body):
                n = ind(src[i + 1])
            else:
                n = block_indent(src, i)
            out.append(" " * n + "trace_state")
            marks[len(out)] = m.group(1)
    return "\n".join(out) + "\n", marks


def files():
    return sorted(glob.glob(os.path.join(PROJ, "manuscript", "*.md")))


class Block:
    def __init__(self, f, m, text):
        self.f, self.name = f, os.path.basename(f)
        self.line = text[:m.start()].count("\n") + 1
        self.code, self.start, self.end = m.group(1), m.start(), m.end()
        self.head = self.code.split("\n")[0]
        self.kind = next((k for k in ("新しい画面", "続き", "試す", "わざと間違える", "読むだけ", "練習") if self.head.startswith("-- " + k)),
                         "import" if self.head.startswith("import Mathlib") else "?")
        a = re.match(r"-- 練習 ([\d.]+)( の答え)?", self.head)
        self.no = a.group(1) if a else None
        if a and a.group(2):
            self.kind = "答え"
        inner = self.kind == "import"  # Mathlib の枠では、印を 2 行目より後ろに書く
        self.wrong = self.kind == "わざと間違える" or (inner and "\n-- わざと間違える" in self.code)
        self.quiz = self.kind == "練習" or (inner and bool(re.search(r"\n-- 練習 [\d.]+$", self.code, re.M)))
        self.texts, self.msgs = [], []

    @property
    def where(self):
        return f"{self.name}:{self.line}"


def collect():
    blocks = []
    for f in files():
        t = open(f).read()
        prev = None
        for m in re.finditer(r"^```(lean|text|python)\n(.*?)^```$", t, re.M | re.S):
            if m.group(1) == "lean":
                m2 = re.compile(r"^```lean\n(.*?)^```$", re.M | re.S).match(t, m.start())
                prev = Block(f, m2, t)
                blocks.append(prev)
            elif m.group(1) == "python":
                prev = None  # Python の返事は check_examples.py が照らす
            elif prev:
                prev.texts.append((m.group(2), t[:m.start()].count("\n") + 1))
    return blocks


DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:noncomputable )?(?:theorem|def|abbrev|structure|class|inductive|instance)\s+([A-Za-z_][\w.']*)", re.M)


def last_name(code, old):
    """枠の最後の宣言の呼び名。名前の無い instance は「Group Cube の登録」と呼ぶ"""
    got = re.findall(r"^(?:@\[[^\]]*\]\s*)?(?:noncomputable )?(?:(?:theorem|def|abbrev|structure|class|inductive)\s+([A-Za-z_][\w.']*)|instance : ([\w ]+?) :?=|instance : ([\w ]+?) where)", code, re.M)
    if not got:
        return old
    a, b, c = got[-1]
    return a or (b or c) + " の登録"


def build(blocks):
    """枠ごとに（貼る画面の前の部分, 自分）を決める。done は前の章までの画面、screen はこの章で足した分"""
    done, screen = "", ""
    at, last, chap = {}, "", None
    for b in blocks:
        if b.name != chap:
            done, screen, chap = done + screen, "", b.name
        if b.kind == "新しい画面":
            done, screen, last = "", "", "上の枠"
        if b.kind == "import":
            b.done, b.pre = "", ""
        elif b.kind == "答え":
            if b.no not in at:
                sys.exit(f"✖ {b.where}: 練習 {b.no} の問題がありません")
            b.done, b.pre = at[b.no]
        else:
            b.done, b.pre = done, screen
        b.after = last
        if b.kind == "練習":
            at[b.no] = (done, screen)
        if b.kind in ("続き", "新しい画面"):
            screen += b.code + "\n"
            last = last_name(b.code, last)
        b.all = done + screen


def run(b):
    if b.kind == "読むだけ":
        return
    body, marks = instrument(b.code)
    pre = module(b.done) + b.pre
    n = pre.count("\n")
    for line, sev, data in lean(pre + body):
        if line <= n:
            if sev == "error":
                b.msgs.append(("error", "（前の枠で）" + data, None))
            continue
        k = marks.get(line - n)
        b.msgs.append((sev, data, k))


norm = lambda s: re.sub(r"\s+", " ", s).strip()
shown = lambda sev, d: ("error: " if sev == "error" else "warning: " if sev == "warning" else "") + d


def wid(l):
    return sum(1 / 0.6 if unicodedata.east_asian_width(c) in "WF" else 1 for c in l)


def wrap(t):
    """長い 1 行（#eval のリストなど）を、空白の所で折る"""
    out = []
    for l in t.split("\n"):
        pad = " " * (ind(l) + 2)
        while wid(l) > WIDTH:
            good = [m.start() + (1 if m.group()[0] == "," else 0) for m in re.finditer(r" (?:=|→|↔|:=) |, (?=[(\[{])", l)]
            cut = max((i for i in good if i > ind(l) + 2 and wid(l[:i]) <= WIDTH), default=None) or max((i for i, c in enumerate(l) if c == " " and wid(l[:i]) <= WIDTH and l[:i].strip()), default=None)
            if cut is None:
                break
            out.append(l[:cut])
            l = pad + l[cut + 1:]
        out.append(l)
    return "\n".join(out)


def check(b):
    bad = []
    say = lambda s: bad.append(f"✖ {b.where} {s}")
    for i, l in enumerate(b.code.split("\n")):
        w = wid(l)
        if w > WIDTH + 0.9:
            say(f"{i + 1} 行目が {w:.0f} 字")
    if b.code.count("\n") > 40:
        say(f"枠が {b.code.count(chr(10))} 行")
    if b.kind == "?":
        say("1 行目に、どこに貼るかがありません：" + b.head)
    if b.kind == "読むだけ":
        have = {norm(re.sub(r"--.*", "", l)) for l in (b.done + b.pre).split("\n")}
        for l in b.code.split("\n")[1:]:
            l = norm(re.sub(r"--.*", "", l))
            if l and l != "…" and l not in have:
                say(f"「{l}」が、前の枠にありません")
        return bad
    errs = [d for s, d, _ in b.msgs if s == "error"]
    warns = [d for s, d, _ in b.msgs if s == "warning"]
    if b.wrong:
        if not errs:
            say("エラーが出ません")
    elif errs and errs[0].startswith("（前の枠で）"):
        return []
    elif errs:
        say("エラー：" + errs[0][:600])
    if b.quiz:
        if "sorry" not in b.code:
            say("練習に sorry がありません")
        warns = [w for w in warns if "sorry" not in w]
    elif "sorry" in re.sub(r"--.*", "", b.code):
        say("sorry が残っています")
    joined = norm(" ".join(shown(s, d) for s, d, _ in b.msgs))
    for t, line in b.texts:
        for l in t.split("\n"):
            if wid(l) > WIDTH + 0.9:
                bad.append(f"✖ {b.name}:{line} 返事の行が {wid(l):.0f} 字：{l[:60]}")
        for piece in re.split(r"^\s*…\s*$", t, flags=re.M):
            if norm(piece) and norm(piece) not in joined:
                bad.append(f"✖ {b.name}:{line} Lean の返事と違います：{norm(piece)[:160]}")
    if warns and not b.wrong:
        say("警告：" + warns[0][:200])
    return bad


def memo(code):
    seen = []
    for c in re.findall(r"⁻¹|ᵒᵖ|.", code, flags=re.S):
        if c in MARK or (ord(c[0]) > 127 and ("　" <= c[0] <= "鿿" or "＀" <= c[0] <= "￯")) or ord(c[0]) <= 127 or c in seen or c in "…—":
            continue
        if c not in KEYS:
            sys.exit(f"打ち方が未登録：{c!r}\n{code[:200]}")
        seen.append(c)
    return "打ち方：" + "、".join(f"`{c}` は `{KEYS[c]}`" for c in seen) + "\n" if seen else ""


def fill(blocks):
    for f in files():
        t = open(f).read()
        out, pos = "", 0
        mine = [b for b in blocks if b.f == f]
        for i, b in enumerate(mine):
            out += t[pos:b.start]
            end = mine[i + 1].start if i + 1 < len(mine) else len(t)
            code, rest = b.code, t[b.end:end]
            if b.kind == "続き":
                code = f"-- 続き：{b.after} の下に貼る\n" + code.split("\n", 1)[1]
            rest = re.sub(r"\A\n\n打ち方：[^\n]*\n", "\n", rest)
            mm = "" if b.kind == "読むだけ" else memo(code)
            msgs = [(s, d, k) for s, d, k in b.msgs if not (s == "warning" and "sorry" in d)]

            def rep(m):
                if any("（前の枠で）" in d for _, d, _ in b.msgs):
                    return m.group(0)
                k = m.group(1)
                if not k:
                    return "\n".join(wrap(shown(s, d)) for s, d, _ in msgs)
                got = [shown(s, d) for s, d, x in msgs if x == k] if k in MARK else [shown(*msgs[int(k) - 1][:2])]
                return "\n\n".join(wrap(g) for g in got) or "@@" + k
            rest = re.sub(rf"@@([{MARK}]|\d*)", rep, rest)
            out += f"```lean\n{code}```" + (f"\n\n{mm}" if mm else "") + (rest if not mm else rest[1:] if rest.startswith("\n") else rest)
            pos = end
        out += t[pos:]
        if out != t:
            open(f, "w").write(out)
            print("書き換え：", os.path.basename(f))


def main():
    blocks = collect()
    build(blocks)
    only = next((a for a in sys.argv[1:] if re.fullmatch(r"\d\d", a)), None)
    todo = [b for b in blocks if not only or b.name.startswith(only)]
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(run, todo))
    if "--show" in sys.argv:
        for b in todo:
            print(f"===== {b.where} {b.head}")
            for s, d, k in b.msgs:
                print(f"[{s}{k or ''}] {d}")
    if "--fill" in sys.argv:
        fill(todo if not only else [b for b in blocks if b in todo]) if not only else fill_only(todo)
        blocks = collect(); build(blocks)
        todo = [b for b in blocks if not only or b.name.startswith(only)]
        with ThreadPoolExecutor(4) as ex:
            list(ex.map(run, todo))
    bad = [x for b in todo for x in check(b)]
    first = next((d for b in todo for _, d, _ in b.msgs if d.startswith("（前の枠で）")), None)
    if first:
        bad.append("✖ 画面の途中でエラー（この先の枠は見ていません）：" + first)
    print("\n".join(bad))
    n = lambda k: sum(b.kind == k for b in todo)
    print(f"{len(todo)} 枠（わざと間違える {n('わざと間違える')}・練習 {n('練習')}・答え {n('答え')}・Mathlib {n('import')}）、返事 {sum(len(b.texts) for b in todo)} 個。", "OK" if not bad else f"食い違い {len(bad)} 件")
    sys.exit(1 if bad else 0)


def fill_only(todo):
    names = {b.f for b in todo}
    global files
    old = files
    files = lambda: sorted(names)
    fill(todo)
    files = old


if __name__ == "__main__":
    main()
