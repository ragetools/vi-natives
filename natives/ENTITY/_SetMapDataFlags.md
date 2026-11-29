---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_MAP_DATA_FLAGS

```c
// 0xABADDE9E489FCD2A
void _SET_MAP_DATA_FLAGS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A360",
 "calls": 129,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_MAP_DATA_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14446b330(hash, struct*): container table DAT_14ab76980 as E4F7, FUN_142dfe620 sets/clears bits +0x214..+0x222; sorts between SET_FOCUS_POS_AND_VEL and 6879; no new evidence"
}
```
