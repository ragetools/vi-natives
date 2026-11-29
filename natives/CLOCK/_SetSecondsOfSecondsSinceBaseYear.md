---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _SET_SECONDS_OF_SECONDS_SINCE_BASE_YEAR

```c
// 0xAF864E5A1784B7A6
void _SET_SECONDS_OF_SECONDS_SINCE_BASE_YEAR(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8910",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int* seconds, int s): 0x145dad1a0 splits (0x1451acfb0), rewrites the time with 0x144ebb720(&h, h +0x10, m +0x14, s = arg, 0), re-encodes from 1970 (0x145351dc0, 0x7b2); same family as _SET_MINUTES_OF_SECONDS_SINCE_BASE_YEAR"
}
```
