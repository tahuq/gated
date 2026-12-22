"""Minor units checks for monetary amounts (python, single file, no dependencies)"""
import re
import sys

MINOR = {
    "JPY": 0, "KRW": 0, "VND": 0, "CLP": 0,
    "USD": 2, "EUR": 2, "GBP": 2, "CAD": 2, "AUD": 2, "CHF": 2, "INR": 2, "CNY": 2,
    "KWD": 3, "BHD": 3, "OMR": 3, "JOD": 3, "TND": 3,
}
LINE = re.compile(r"^(?:(?P<c1>[A-Z]{3})\s+)?(?P<num>-?\d+(?:\.(?P<frac>\d+))?)(?:\s+(?P<c2>[A-Z]{3}))?$")


def check_line(line: str):
    """Return (problem, fixed_line). fixed_line is None when there is no safe fix."""
    m = LINE.match(line.strip())
    if not m:
        return "expected an amount with a 3-letter currency code", None
    code = m.group("c1") or m.group("c2")
    if code is None:
        return "no currency code", None
    if code not in MINOR:
        return f"no minor-unit data for {code}", None
    want = MINOR[code]
    frac = m.group("frac") or ""
    have = len(frac)
    if have == want:
        return None, None
    if have > want and set(frac[want:]) != {"0"}:
        return f"{code} has {want} minor-unit digits, amount has {have} with non-zero extra digits", None
    whole = m.group("num").split(".")[0]
    fixed_num = whole + ("." + (frac + "0" * want)[:want] if want else "")
    fixed = f"{code} {fixed_num}" if m.group("c1") else f"{fixed_num} {code}"
    return f"{code} has {want} minor-unit digits, amount has {have}", fixed


def amount_lines(text: str):
    return [(n, l.strip()) for n, l in enumerate(text.splitlines(), 1) if l.strip() and not l.lstrip().startswith("#")]


def run(args: list[str]) -> int:
    if len(args) != 1:
        print("usage: gated FILE|-", file=sys.stderr)
        return 2
    try:
        if args[0] == "-":
            text = sys.stdin.read()
        else:
            with open(args[0], encoding="utf-8") as fh:
                text = fh.read()
    except (OSError, UnicodeDecodeError) as exc:
        print(f"gated: cannot read {args[0]}: {exc}", file=sys.stderr)
        return 2
    bad = 0
    for no, line in amount_lines(text):
        problem, _fix = check_line(line)
        if problem:
            bad += 1
            print(f"{args[0]}:{no}: {line}: {problem}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
