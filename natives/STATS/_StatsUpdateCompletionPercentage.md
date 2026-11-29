---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _STATS_UPDATE_COMPLETION_PERCENTAGE

```c
// 0xE2A6E72E9658F6D8
void _STATS_UPDATE_COMPLETION_PERCENTAGE(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04464B90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int, float) -> 140f96f00 posts message 0xd6 only when 0 <= value <= 100.0 (constant 0x146159c58); gamemodes passes a stat id's index and a value only when >= the stored STAT_ID_GET_FLOAT; completion word from one call site"
}
```
