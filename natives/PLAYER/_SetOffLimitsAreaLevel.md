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
 "estimate_evidence": "confidence:low: (area,int) -> FUN_144511ee0: script area (FUN_144f1f810) extension type 0x71 (FUN_144f93d60), its record FUN_14053eec0(+0x48), a Guid-keyed lookup in DAT_14a922c08, then FUN_143b34e40(arg); story scripts pass (area,14) right before 0x23B6603D00ED49EC"
}
```
