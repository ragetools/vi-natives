---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _STATS_UPDATE_OVERALL_COMPLETION_PERCENTAGE

```c
// 0x0C32ECC43A566964
void _STATS_UPDATE_OVERALL_COMPLETION_PERCENTAGE(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464BE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float) -> 1420f30b0 calls 140f96f00 with index 0: same message 0xd6 as 0xE2A6E72E; gamemodes clamps to 99.9 and posts only when >= STAT_ID_GET_FLOAT of {0xD3526971, 0, mode}"
}
```
