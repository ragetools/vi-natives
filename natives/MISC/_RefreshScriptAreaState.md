---
ns: MISC
confidence: rage.tools estimate low
---
## _REFRESH_SCRIPT_AREA_STATE

```c
// 0xE63049942B4F0B55
void _REFRESH_SCRIPT_AREA_STATE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504940",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_REFRESH_SCRIPT_AREA_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the script area (FUN_144f1f810) and inserts its id (+0x14) with the bool into a hash set on manager 0x149e256f0 once; storyhubs passes _GET_SCRIPT_AREA_FROM_NAME_HASH result and 0."
}
```
