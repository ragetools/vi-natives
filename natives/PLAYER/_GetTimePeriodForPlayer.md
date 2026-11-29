---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_TIME_PERIOD_FOR_PLAYER

```c
// 0x6FD083FFCF8D1155
int _GET_TIME_PERIOD_FOR_PLAYER(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502000",
 "calls": 103,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_TIME_PERIOD_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player id jason/lucia) -> 0..6: FUN_1445162c0 buckets record float +0x144 through the 7-entry table at manager +0x140 (6 when no record); no string or sibling fixes the noun"
}
```
