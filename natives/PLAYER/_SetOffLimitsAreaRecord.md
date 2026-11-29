---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_OFF_LIMITS_AREA_RECORD

```c
// 0x23B6603D00ED49EC
void _SET_OFF_LIMITS_AREA_RECORD(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506E30",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_OFF_LIMITS_AREA_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct*) -> FUN_144511c60: struct {+4 Guid, +0x14 area, +0x20 int} resolved by FUN_14450f650 then the same Guid map DAT_14a922c08/ef0; called right after 0xC38B with that area"
}
```
