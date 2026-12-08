"""TypeScript prompt formula entry, hostile-reviewer edition."""
from pathlib import Path as _TsPath

_TS_FORMULA = (
    "Build [APP] as if a hostile reviewer will read every line. "
    "Role: principal engineer. Rules: strict mode on, unknown over any, "
    "parse don't validate, one responsibility per file, dependency "
    "injection for time/random/IO, deterministic tests with fixed seeds, "
    "no console.log in shipped code. Deliver: file tree, code, tests, "
    "and a verification log showing tsc, tests and one manual edge-case "
    "run. If a requirement is ambiguous, state your interpretation "
    "and proceed."
)


def _ts_emit() -> None:
    _ts_out = _TsPath("/output/entry.txt")
    _ts_out.parent.mkdir(parents=True, exist_ok=True)
    _ts_out.write_text(_TS_FORMULA, encoding="utf-8")


if __name__ == "__main__":
    _ts_emit()
