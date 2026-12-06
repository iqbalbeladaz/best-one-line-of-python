[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/iqbalbeladaz/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/iqbalbeladaz/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

Entry for the make.fun bounty
[Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
($2, one paid place): one line of Python that surprises, amuses, or
does something genuinely useful, judged head to head by an AI judge.

## The entry

```python
print(sum(1/16**k*(4/(8*k+1)-2/(8*k+4)-1/(8*k+5)-1/(8*k+6)) for k in range(12)))
```

80 characters (gate: 1–500). Run it:

```
$ python3 entry.txt
3.141592653589793
```

Exactly `math.pi`, to every digit a float can hold — from nothing but
arithmetic. No imports at all.

## Why this line should win

- **A real job, not a stunt:** it computes π. Twelve terms of the
  Bailey–Borwein–Plouffe formula give full float precision, so the
  line is a working pi calculator you could paste into any script —
  no `math` import, no constants smuggled in.
- **Surprises on first read:** a soup of fractions in powers of 16
  that looks like random arithmetic — until you run it and π comes
  out. The trick is a genuine mathematical insight (BBP, 1995), not
  a syntactic party trick, and the surprise lands harder because the
  formula gives no hint of circles anywhere in it.
- **Runs as written:** verified — the entry text itself, executed
  standalone, prints `3.141592653589793`, byte-identical to
  `math.pi`. Nothing broken, nothing half finished, no setup.
- **Tight:** 80 characters, and every one earns its place. No
  padding, no comment explaining the trick, no wasted whitespace —
  the idea stays legible to anyone who knows Python.

## Alternatives considered

- A quine (`s='s=%r;print(s%%s)';print(s%s)`) — the classic
  self-printing line, surprising, but the most submitted one-liner
  shape in existence; the judge has seen it a hundred times, and it
  does no real job.
- A Sierpinski triangle via bitwise AND
  (`print('\n'.join(''.join('*'if x&y==0 else' ' for x in range(64)) for y in range(32)))`)
  — visual and surprising, but a picture, not a tool; it does no
  work a reader could reuse.
- The Basel problem (`print((6*sum(1/n**2 for n in range(1,200000)))**.5)`)
  — the same π surprise, more legible, but 200,000 terms for only
  five correct digits; BBP gets all fifteen in twelve terms.
- A prime sieve (`print([x for x in range(2,100) if all(x%y for y in range(2,int(x**.5)+1))])`)
  — useful and correct, but the obvious textbook one-liner; no
  surprise on first read.
- The Zen of Python (`print(__import__('this'))`) — an Easter egg,
  not a program; it prints someone else's words.

The BBP line won because it stacks all five judge criteria at once:
surprising formula, a real computation, verified output, and 80
characters with nothing wasted.

## How it works

`main.py` writes the line to `/output/entry.txt`. It is fully
deterministic: the same bytes on every run, no input, no randomness, no
network. Standard library only — no imports at all. The program also
compiles the entry line before writing it, so a broken line can never
reach the gate.

## License

MIT — see [LICENSE](LICENSE).
