---
ns: PED
confidence: rage.tools estimate low
---
## _APPLY_GROUP_FORMATION_FLAG

```c
// 0x7CF9727F0F8AE43A
BOOL _APPLY_GROUP_FORMATION_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC68A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_APPLY_GROUP_FORMATION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, bool) -> bool: 144bef650 resolves the ped group (1459284d0, +0x12e8 bit 0), and when its formation object +0x1250 passes vfunc +0xe0 stores the bool at +0x12df; called after SET_GROUP_SEPARATION_RANGE / formation setup; bracket ALLOW_PERSCHAR_..APPLY_PED_BLOOD_DAMAGE_BY_ZONE"
}
```
