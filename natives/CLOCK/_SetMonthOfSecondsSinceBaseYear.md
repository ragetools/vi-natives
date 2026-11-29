---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _SET_MONTH_OF_SECONDS_SINCE_BASE_YEAR

```c
// 0x7C6034E238A3B554
void _SET_MONTH_OF_SECONDS_SINCE_BASE_YEAR(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7820",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int* seconds, int month): 0x145dad270 splits the value with 0x1451acfb0, rewrites the date with 0x1451acd40(struct, day +4, month = arg, year +0xC) and re-encodes from 1970 (0x145351dc0, 0x7b2); sibling of _SET_MINUTES_OF_SECONDS_SINCE_BASE_YEAR just before it"
}
```
