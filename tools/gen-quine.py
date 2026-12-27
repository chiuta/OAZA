#!/usr/bin/env python3
"""Reface copia quine din `const Q` din index.html. De rulat la FIECARE lansare, după injectarea kitului,
urmat de: node <fff-kit>/build.mjs fixcsp <dir> (hash-ul scriptului aplicației din CSP).
`--check` verifică doar că Q corespunde paginii."""
import base64, pathlib, re, sys

page = pathlib.Path(__file__).resolve().parent.parent / "index.html"
src = page.read_bytes().decode("utf-8")


def sub1(pattern, repl, text):
    out, n = re.subn(pattern, lambda m: repl(m), text)
    if n != 1:
        sys.exit(f"gen-quine: aștept o singură potrivire pentru {pattern!r}, am găsit {n}")
    return out


shell = sub1(r'(const Q=")[A-Za-z0-9+/=]*(")', lambda m: m[1] + "@@Q@@" + m[2], src)
shell = sub1(r'(<script id="oaza-data" type="application/json">)[^<]*(</script>)', lambda m: m[1] + "@@D@@" + m[2], shell)
shell = sub1(r'<meta http-equiv="Content-Security-Policy"[^>]*>', lambda m: "@@C@@", shell)
q = base64.b64encode(shell.encode("utf-8")).decode("ascii")
new = sub1(r'(const Q=")[A-Za-z0-9+/=]*(")', lambda m: m[1] + q + m[2], src)
if "--check" in sys.argv:
    sys.exit(0 if new == src else "gen-quine: Q nu corespunde paginii")
page.write_bytes(new.encode("utf-8"))
print("gen-quine: Q refăcut," if new != src else "gen-quine: neschimbat,", len(q), "caractere")
