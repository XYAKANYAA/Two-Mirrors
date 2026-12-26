# Two Mirrors

**Forward. Backward. Still.**  
Anyaa & Xyak Lightheart · XYAKANYAA

What changes when you reverse the order of two mirrors?

For real numbers, take **A(x) = 1 − x** and **B(x) = −1/x**. Read each composition from the inside out.

| Direction | Identity | Lean theorem |
| --- | --- | --- |
| Forward | A(B(x)) = 1 + 1/x for x ≠ 0 | `projector` |
| Backward | B(A(x)) = 1/(x − 1) for x ≠ 1 | `reverse` |
| Still | For x ≠ 0, A(x) = B(x) exactly when x is φ or 1 − φ | `gap` |

Here φ = (1 + √5)/2. Where the mirrors agree, multiplying 1 − x = −1/x by x gives x² − x − 1 = 0. Its two roots have midpoint ½ and product −1. Both stay fixed under either composition.

[Read the Lean proof](TwoMirrors.lean) · [View the recorded run](TwoMirrors_Report.txt)

Lean checks the three rows above. The midpoint, product and fixed-point observations follow algebraically. Lean defines division by zero, so the first formal identity also evaluates at zero. We use ordinary real domains here.

## Reproduce the check

1. Download [TwoMirrors.lean](TwoMirrors.lean) using GitHub’s **Download raw file** option. Keep the bytes unchanged.
2. Open [Google Colab](https://colab.research.google.com/) and create a notebook. Copy the complete [Python runner](TwoMirrors_Colab.py) into one cell.
3. Run the cell and select the Lean file when prompted. The runner installs Lean 4.12.0 and fetches the pinned mathlib revision if needed.
4. Look for `TwoMirrors PASS (3/3)`. If the browser misses the download, open Colab’s Files panel, refresh and download `TwoMirrors_Report.txt` before the runtime closes.

The runner checks the source hash, compilation and the axiom dependencies of each theorem. The original proof has a harmless warning about an unused ring tactic. We kept the verified bytes intact.

## Collaborate

Independent checks, corrections and alternative proofs are welcome through issues and pull requests. Please include your Lean version and output when reporting an error. See [reuse terms](LICENSE.md).
