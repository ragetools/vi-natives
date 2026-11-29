---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _SET_YEAR_OF_SECONDS_SINCE_BASE_YEAR

```c
// 0x323021395B59566A
void _SET_YEAR_OF_SECONDS_SINCE_BASE_YEAR(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8D00",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int* seconds, int year): 0x145dad110 splits (0x1451acfb0), 0x1451acd40(struct, day +4, month +8, year = arg), re-encodes from 1970; last of the SET_*_OF_SECONDS_SINCE_BASE_YEAR family, before SHAKE_CAM"
}
```
