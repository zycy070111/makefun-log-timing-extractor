# Smallest Log Timing Extractor

Reads log lines from stdin and prints the total of all millisecond values found between `took=` and `ms`. Lines without `took=` add nothing. Handles multiple values per line, decimals, comma-grouped numbers, and negative values, using exact decimal arithmetic so totals like `0.1 + 0.2` print as `0.3`.

## Usage

```bash
python3 main.py < log
```

Example input:

```
request took=120ms
cache took=30ms
no timing here
```

Output:

```
150
```

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/zycy070111/makefun-log-timing-extractor/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/zycy070111/makefun-log-timing-extractor/reward.svg)

Entered on [make.fun](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34) (ref: 6syxhnzg)
