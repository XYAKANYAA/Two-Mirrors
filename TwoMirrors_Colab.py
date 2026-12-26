from google.colab import files
from pathlib import Path
import hashlib, os, re, subprocess, tempfile

tc = "leanprover/lean4:v4.12.0"
rev = "809c3fb3b5c8f5d7dace56e200b426187516535a"
expected = "3b445bf81eb8b05801be9244b68d6873f95eeb818dbc3a9099ab258ecf457fbf"
root = Path("/content")
report = root / "TwoMirrors_Report.txt"
project = root / "universal_housing_lean412"
os.environ["PATH"] = str(Path.home()/".elan/bin") + ":" + os.environ["PATH"]
os.environ["ELAN_TOOLCHAIN"] = tc
log = []

def say(msg):
    print(msg, flush=True)
    log.append(str(msg))

def run(*cmd, cwd=root):
    p = subprocess.run(cmd, cwd=cwd, text=True, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, timeout=1800)
    say(p.stdout.strip())
    if p.returncode:
        raise RuntimeError(f"{cmd[0]} exited with {p.returncode}")
    return p.stdout.strip()

try:
    print("Upload TwoMirrors.lean")
    (name, src), = files.upload().items()
    digest = hashlib.sha256(src).hexdigest()
    say(f"{name} | SHA256 {digest}")
    if digest != expected:
        raise ValueError("Source differs from the original TwoMirrors.lean")

    if not (Path.home()/".elan/bin/elan").exists():
        run("bash", "-o", "pipefail", "-c",
            "curl -fsSL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none")
    run("elan", "toolchain", "install", tc)

    def revision():
        return run("git", "-C", ".lake/packages/mathlib", "rev-parse", "HEAD", cwd=project)

    if not ((project/"lake-manifest.json").exists()
            and (project/".lake/packages/mathlib/.git").exists()
            and revision() == rev):
        project = Path(tempfile.mkdtemp(dir=root))
        (project/"lean-toolchain").write_text(tc + "\n")
        (project/"lakefile.lean").write_text(
            'import Lake\nopen Lake DSL\npackage mirrors where\n'
            'require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "' + rev + '"\n')
        run("lake", "update", cwd=project)

    if revision() != rev:
        raise RuntimeError("Unexpected mathlib revision")
    run("lake", "exe", "cache", "get", cwd=project)
    run("lake", "env", "lean", "--version", cwd=project)
    with tempfile.TemporaryDirectory(dir=project) as tmp:
        f = Path(tmp)/"TwoMirrors.lean"
        f.write_bytes(src)
        out = run("lake", "env", "lean", str(f.relative_to(project)), cwd=project)

    allowed = {"propext", "Classical.choice", "Quot.sound"}
    audit = dict(re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", out))
    passed = 0
    for key in ("projector", "reverse", "gap"):
        n = "TwoMirrors." + key
        ok = (f"'{n}' does not depend on any axioms" in out or
              (n in audit and set(map(str.strip, audit[n].split(","))) <= allowed))
        say(n + (" PASS" if ok else " FAIL"))
        passed += int(ok)
    if passed != 3 or "sorryAx" in out:
        raise RuntimeError("Axiom audit incomplete or unexpected dependency")
    say("TwoMirrors PASS (3/3)")
except Exception as exc:
    say(f"RESULT FAIL | {exc}")
    raise
finally:
    report.write_text("\n".join(log), encoding="utf-8")
    print("Report saved at", report, flush=True)
    files.download(str(report))
