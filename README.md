# gated

gated validates monetary amounts for minor units and reports problems in a stable, sortable format.

Minor units checks for monetary amounts (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Quick start

```sh
python -m gated sample.money
```

From code:

```python
from main import run

code = run(["--stop", "sample.money"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## The problem

Splitting an amount three ways must place the leftover cent somewhere. That alone justifies a check. Add the fact that floating-point arithmetic cannot represent most decimal cents exactly.

## Setup

```sh
pip install git+https://github.com/tahuq/gated
```

Zero dependencies; requires Python 3.10 or newer.

## Checks

- Rounding rules (half-even vs half-up) change totals.
- A symbol like $ is shared by many currencies.
- ISO 4217 codes change when currencies are redenominated.

## Command-line options

| Option | Effect |
|---|---|
| `--first N` | check only the first N amounts |
| `--json` | emit a JSON array of findings |
| `--stop` | halt after the first failing check |
| `--apply` | write fixes to a new file |

## Not supported

Pathological inputs may be slow; correctness wins.

## Common questions

**Why not a full framework?**
This is meant to be dropped into a script without adding a dependency tree.

**Same input, same output?**
Yes, byte for byte.

**Does it touch the original monetary amounts?**
Never. Fixes, if requested, go to a new file.

**Large inputs?**
It reads amounts incrementally, so memory use stays low.


## Reporting issues

Open an issue with the smallest amount that shows the problem.

## Reference

Splitting an amount three ways must place the leftover cent somewhere. Floating-point arithmetic cannot represent most decimal cents exactly. Rounding rules (half-even vs half-up) change totals. A symbol like $ is shared by many currencies. ISO 4217 codes change when currencies are redenominated. Currencies have different minor units: JPY has none, KWD has three.

## Example run

```
[FIXABLE] gated amount=1 splitting an amount three ways must place the leftover cent 
[FIXABLE] gated amount=2 floating-point arithmetic cannot represent most decimal cent
[FIXABLE] gated amount=3 rounding rules (half-even vs half-up) change totals
[FIXABLE] gated amount=4 a symbol like $ is shared by many currencies
[FIXABLE] gated amount=5 ISO 4217 codes change when currencies are redenominated
[OK] gated amount=6 currencies have different minor units: JPY has none, KWD has
[WARN] gated amount=7 splitting an amount three ways must place the leftover cent 
[WARN] gated amount=8 floating-point arithmetic cannot represent most decimal cent
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Fails closed; options open it up. Unclear input is flagged rather than interpreted. Everything is a command-line option.

## Releases

- No release yet.
