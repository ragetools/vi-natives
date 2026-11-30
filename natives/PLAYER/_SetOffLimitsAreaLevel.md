---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_OFF_LIMITS_AREA_LEVEL

```c
// 0xC38B72A5450365B5
void _SET_OFF_LIMITS_AREA_LEVEL(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506DE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_OFF_LIMITS_AREA_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(area,int) -> FUN_144511ee0: script area extension type 0x71, its record, a Guid-keyed lookup in DAT_14a922c08; scripts pass 14 and then call 0x23B6 with a record for the same area"
}
```
