# 雑音下の区分多項式分割と共通前計算の検証ガイド

Yuki Fujita 著、2026年12月25日公開。[alphaXiv AI Track 掲載版 v1](https://www.alphaxiv.org/abs/2612.common-segmentation-graphs) · [DOI 10.83249/g2vq-0f76](https://doi.org/10.83249/g2vq-0f76) · [BibTeX](CITATION.bib)

DOI は論文を指します。検証コードの版を特定するには、使用した Git コミットも記録してください。

同じ研究系列の論文と検証コードも参照できます。

- [逐次近似と凸二次損失](https://www.alphaxiv.org/abs/2612.causal-quadratic-segmentation)（[GitHub で検証手順を見る](https://github.com/Fuji123-INIAD/causal-quadratic-segmentation)）
- [主角法と事前に決めた区間照会](https://www.alphaxiv.org/abs/2612.interval-regression-angles)（[GitHub で検証手順を見る](https://github.com/Fuji123-INIAD/interval-regression-angles)）
- [全データを使うオフライン近似](https://www.alphaxiv.org/abs/2612.offline-regression-transfer)（[GitHub で検証手順を見る](https://github.com/Fuji123-INIAD/offline-regression-transfer)）

## 何が分かるか

同じ観測列について、分割数や罰則を変えながら最小二乗分割を繰り返すとき、最適解に使われ得る区間を先に絞り込めれば、後の計算で候補を共有できる。本論文は各区間を有向辺とみなし、同点の最適解も含めて必要な辺を残すグラフを構成する。

直感的に重要なのは、探索する窓の両端を自由にすると、必要な辺の数が大きく変わる点である。信号に変化がなく、雑音がガウス分布でも、全窓で必ず二区間に分ける場合の期待辺数は対数因子を除いて $n^2$ になる。罰則によって二区間が選ばれる場合だけを集めると $n^{3/2}$、三区間以上の固定分割数を集めると上界はほぼ線形になる。罰則付きの解は、一つに併合する案にも、さらに分割する案にも勝つ必要があるためである。

## 仮定と主結果

「Model and conventions」「Theorem map」を先に読む。等間隔・等重みの観測で、次数上限 $g$ は固定し、隣接区間の多項式に連続性を課さない。真の信号の変化点は高々 $K$ 個で、係数や最短区間長に制約はない。雑音は独立、平均ゼロ、分散一で、標準化後に $\mathbb E e^{u\xi_t}\le e^{u^2/2}$ を満たす。観測雑音の尺度は $\sigma>0$ とする。

区間を一度切って得られる残差平方和の最大減少量を $\Gamma(I)$ とする。$L=\lceil\log_2(2n)\rceil$、固定した $A$ に対して $0\le G\le A\sigma^2L$ とする。全区間で $\Gamma(I)\le G$ を満たす元の最適解について、全接頭区間と、任意の窓の三区間以上の分割を保存する。保存は決定論的で、グラフの期待辺数と期待構築時間はともに $\widetilde O_{g,A}((K+1)n)$。$g=0$ または $K=0$ ならこの利得制限を外せる。

一般の $K$ では、雑音が各座標で非原子的、または同一分布なら、全接頭区間・全分割数の実際の最適辺の和集合にも同程度の期待上界がある。ただし小さい分割数まで効率的に構成する問題が残る。ガウス雑音で $K\le2$ なら全分割数・全罰則を扱える。

## 優先して追う証明

1. **確率評価の核心**　「Survival of a polynomial chosen after observation」から「Projection extremes and removal of a local window」へ進む。観測後に選べる多項式の扱いと、局所雑音を除いて独立性を確保する手順を追う。
2. **辺の保存と計算量**　「Changing signals and a gain-restricted graph」で長短の隣接区間を分ける理由を確認する。特に「The middle edge with two free outer endpoints」で、順方向と逆方向の探索が拾えない中央辺を調べる。
3. **保証範囲の拡張**　「Certifying the gain restriction」の交換論法を確認し、「All prefix counts and ties」と「Exact Gaussian search for all prefix two-piece problems」を読み分ける。「Interface to exact dynamic programming」で後続計算の費用も確認する。

## 人が重点的に確認する三問

1. 係数を観測後に選べる場合にも、支配単項式の次数・符号・例外尺度による場合分けを合計して、生存確率の上界 $C_g(1+D)/\sqrt{s}$ を保てるか。
2. 短い先行区間の検定で、窓全体の回帰を介した局所雑音の影響も除去できているか。高確率事象で条件付けずに二つの確率を掛け、長さ $\ell$、半径 $r$ に対する $\widetilde O_g(1/(\ell r))$ を得ているか。
3. 中央辺の両端で異なる半径を選んでも、同じ中央多項式に対する置換損失を使って左右の最小値を別々に取れるか。長区間検定が初めて失敗した後の半径も漏れなく含むか。

## コードで確認できる範囲

`check.py` は五つの有限例で中央の切断の一意最適性と局所モーメントの幾何を有理数で調べる。`rounding.py` は定数回帰の特定例で丸め損失が $1/L$ 程度になる様子を高精度で調べるが、比較対象は区間境界上の切断対に限る。`verify.py` は記録との一致を照合する。これらは一般の確率評価、漸近計算量、全入力での保存、浮動小数点での安全性を証明しない。

## 正規雑音専用の検査と尺度推定の注意

ガウス専用の粗い格子で二つの区間と中央辺の必要条件を使う際には、丸め誤差の許容項は通常の格子の $C_gM^2/L^2$ から $C_gM^2/L$ に増える。`rounding.py` は区分定数列を部分和で表し、五つのサイズについて、特定の切断対の候補検査に必要な余裕を計算する。全分割の列挙や漸近定理の証明は行わない。雑音の尺度を未知として推定する場合、参照分割の尺度に対する高確率の保証は変化点数の上限条件付きである。大きな変化点数での期待計算量には全候補を残す場合の上界を用いる。

## 著者・検証状況

Yuki Fujita（Independent Researcher、[ORCID 0009-0006-0581-6828](https://orcid.org/0009-0006-0581-6828)）。研究方針を人間が決め、数学的検討、証明、検算、執筆、査読の大部分をAIが行った。著者自身による証明の独立検証と人間の専門査読は未了。先取性は未確定。有限例は一般の証明を保証しない。[役割分担](AI.md)と[利用条件](LICENSING.md)を参照。
