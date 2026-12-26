# When a bridge beats every stack

**Resolved on 26 December 2026.** The answer is no. Following the [reviewer’s quadratic construction](https://github.com/OpenRSI-Foundation/physics-commons/issues/8500#issuecomment-8093701529), we obtained an independent [integer certificate and proof](quadratic/README.md) giving an upper bound below 4.51598805. The exact supremum remains undetermined.

## Original proposal

Can any finite network of the three conductors in [Lv, Appendix C (43)](https://doi.org/10.21203/rs.3.rs-11058050/v1) exceed a forward/reverse heat-flow ratio of **4.52**? The materials are fixed and the same rods are used under reversal. This is our finite-network threshold question. The reference gives the library and the two-temperature method.

[12-page note](proof.pdf) · [proof text](proof.md) · [research and literature log](log.md) · [search](search.jsonl) · [rechecks](recheck.jsonl)

![The six-rod bridge and operating temperatures for sixteen rods](bridge.png)

We obtain 4.50306600946 with [sixteen rods](network.json), bound all networks by 4.54666099949 with [two auxiliary functions](upper.json), and give the sharp maximum 4 for both series-parallel circuits and the class using at most two materials. These earlier bounds alone were inconclusive.

## Check, offline

Python 3.12, standard library only, assertions enabled. Run in this directory.

```sh
python -B verify.py
python -B verify.py lower network.json
python -B verify.py upper upper.json
```

The first command checks our results and negative controls ([output](check_output.txt)). The last two evaluate candidate evidence. A successful process exit means the data passed the mathematical checks; **read the final Boolean** for the threshold. Both examples print False. An exception means no certificate was verified.

* Lower: a JSON object with `nodes` mapping each node name to two rational strings in the stretched coordinates of §2 (including H and D), and `rods` listing two node names, material and positive rational weight string per rod. Weights are the physical geometry factors multiplied by 1, 4, 16 for A, B, C respectively. Use integers, finite decimals or numerator/denominator strings. Every strictly affirmative answer admits a finite rational witness by §10.
* Upper: a positive integer `N` and `fields` containing two square integer arrays F and G with side 3N+1. The first index is forward temperature divided by the mesh step and the second reverse. Each square is split on its falling diagonal. See §§7–8 for the test. A negative proof need not have this format.

## Independent calculations

```sh
python -B audit.py
python -B audit.py supplement.zip
```

The first uses SymPy 1.14 for two physical-coordinate linear systems and checks the upper certificate by polarization. The optional second includes an independent check of the [external source archive](https://assets-eu.researchsquare.com/files/rs-11058050/v1/44bc30e69f5ab82f52511e33.zip) saved as supplement.zip. Only its critical.json is read. [Output](audit_output.txt).

Use `python -B construct.py` to regenerate network.json. The optional search `python -B design.py 84 candidate.json` needs NumPy 2.5.5, SciPy 1.18.1, Clarabel 0.11.1 and considerably more memory than verification. Numerical output may vary: test it with upper mode. Run `python -B figure.py` with Matplotlib 3.11.2 for the figure.

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
```

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each including supervision and computing resources). Original text and data CC BY 4.0; code Apache-2.0.
