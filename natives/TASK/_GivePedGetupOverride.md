---
ns: TASK
confidence: rage.tools estimate low
---
## _GIVE_PED_GETUP_OVERRIDE

```c
// 0x24871E0CADE84849
void _GIVE_PED_GETUP_OVERRIDE(Entity p0, int p1, int p2, int p3, float p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044BF7B0",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "TASK::_GIVE_PED_GETUP_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4c80(ped, int, set hash, direction hash, float): ped check FUN_14506d5a0, looks the (set, direction) pair up in map DAT_14ab73ae8 (0x110-byte buckets), FUN_1430455d0 creates an object (FUN_140871a00, FUN_141ba5cc0 with the float) and installs it on the ped (FUN_140871790); zeros clear it; escapetime passes \"gameplay@ai_getup@male_generic@enter@to_prone@cuffed\" (0x1C2571B7)"
}
```
