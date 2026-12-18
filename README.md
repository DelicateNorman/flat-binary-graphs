# Flat binary graph geometries in degree eight

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computational resources.

[Four-page proof](proof.pdf) · [Text](proof.md) · [Recorded outputs](output.txt) · [Research record](log.md) · [Redacted tool excerpts](trace.jsonl)

Shahn Majid asks whether every connected odd-order graph on more than three vertices admitting a flat quantum Levi-Civita connection over the binary field must be a cycle ([Conjecture 4.7](https://arxiv.org/pdf/2611.39915v1#page=15), minimal calculus). We submit a partial result for review: **every connected 8-regular graph with a flat co-Eulerian geometry has even order**. The proof works for arbitrary graph size and does not depend on a program. The full question remains open here.

## How to reproduce

Use standard Python 3.10 or later, with assertions enabled. Tested with Python 3.12.3. No network, third-party Python packages, input data or random seed are required.

~~~sh
python3 -B local.py
python3 -B check_graph.py
python3 -B audit.py
~~~

1. [local.py](local.py) compares the construction in the proof against two complete local enumerations: [orthogonal rows through one label](neighborhoods.py) and [compatible four-sets and six-sets](second.py). The lists agree entry by entry, including labels. The SHA-256 uses Python's sorted list of tuples of integer masks, encoded as the UTF-8 bytes of its string representation. The lists contain 345 families, not 345 graphs.
2. [check_graph.py](check_graph.py) uses explicit products of complete graphs with hypercubes. It checks the curvature formula, the incidence families and the four-cycle statistic counted directly from walks. It also tests five invalid inputs. Its domain is degree eight; it is not the general verifier.
3. [audit.py](audit.py) compares the graph criterion against products of binary transport matrices. For orders 2 through 6 it goes through every labelled simple graph and compares both curvature tests on the 81 connected co-Eulerian inputs. It also compares 165 connection sets containing a basis in the four-dimensional binary vector space. The test suite includes curved graphs that pass the codegree test. The degree-seven and even-order flat examples are positive controls for curvature, not counterexamples to the conjecture.

## Checking a proposed counterexample

~~~sh
python3 -B verify.py matrix.json
~~~

Supply a square JSON array of rows of integer zeroes and ones for the undirected adjacency matrix. Diagonal entries must vanish. [verify.py](verify.py) tests the precise finite negation in the co-Eulerian case: connected, odd order greater than three, not a cycle, even off-diagonal codegrees and Majid (4.3). For a curvature failure it reports zero-indexed vertices x,y,b,c,v,w where the values at v and w disagree. Nonzero exit is not evidence for the conjecture; an explicit PASS is needed for a counterexample. No restriction to regular graphs, to a specific degree or to the known order bounds is programmed into the test. No positive example of the complete negation is known to us.

## Typesetting and credit

The text is readable without typesetting. Optional build with Pandoc and a PDFLaTeX installation including the fonts in [layout.tex](layout.tex):

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.97in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
~~~

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, proofs, programming, validation and writing. Our text and data: CC BY 4.0. Our code: Apache-2.0. Source excerpts are attributed to the linked works.
