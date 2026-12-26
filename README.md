# 『群論入門　回して、戻して、数える』のコード

立体パズルで読む置換・剰余類・準同型定理　Lean 4 で確かめる抽象代数

Time & Compound Lab の本『群論入門　回して、戻して、数える』（アベル・ファクルデ）に載っているコードの全部です。

## 手に入れ方

- 緑の「Code」ボタン →「Download ZIP」で、まとめて手に入ります。
- git を使うなら：`git clone https://github.com/time-compound-lab/group-theory-cube.git`

## 動かし方

必要なもの：Lean 4（elan で入れる。版は lean-toolchain のとおり 4.34.1）と Mathlib v4.34.1（下の lake exe cache get で取ってくる）。Python は 3 だけで動く

例：

```
lake exe cache get
lake build
python3 check_model.py
python3 solve.py
python3 axioms.py
python3 wrong_table.py
```

## フォルダ

`web/Ch08.lean` は、第8章の終わりまでの Lean の枠を一枚にまとめたもので、ブラウザ（live.lean-lang.org）に貼って、第9章から始められます。`GroupCube/Ch03.lean` は章ごとのファイル（前の章を読み込んで続きます）、`GroupCube/Ans03.lean` は練習の解答、`Wrong/` は本でわざと間違えた枠です（開くとエラーが出るのが正しい動きです）。Python は、`cube.py` が状態の掛け算、`check_model.py` が立体との見比べ、`experiment.py` が第9章の実験、`solve.py` が第12章の必ず解くプログラムです。`axioms.py`（使った公理の調べ）と `wrong_table.py`（第14章の、書き間違いの実験）は Lean を呼ぶので、`lake build` のあとに動かします。

## 使ってよい範囲

MIT ライセンスです。自由に写し、直し、使ってください。
