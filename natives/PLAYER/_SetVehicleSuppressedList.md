---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SUPPRESSED_LIST

```c
// 0x6A9862855B3B2CB4
void _SET_VEHICLE_SUPPRESSED_LIST(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04509010",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_VEHICLE_SUPPRESSED_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int[]) -> FUN_14450f8e0: copies the script int array into a heap list and calls FUN_143108c80(count, list); null or empty calls FUN_1408906f0(&DAT_149e25670) to clear it; arrays from constants or a global; what the ints are is unknown; must sort before SET_WANTED_LEVEL_DIFFICULTY (0x4509060)"
}
```
