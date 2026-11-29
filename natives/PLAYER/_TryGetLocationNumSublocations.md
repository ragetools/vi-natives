---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_NUM_SUBLOCATIONS

```c
// 0x5200D00C0C67AB21
int _TRY_GET_LOCATION_NUM_SUBLOCATIONS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04509DD0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_NUM_SUBLOCATIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> int via FUN_145af6930: DAT_149e25720 store entry (0x40 bytes), count +0x44 (0 when absent); scripts allocate an array of that size and fill it with 0xA879(id, i)"
}
```
