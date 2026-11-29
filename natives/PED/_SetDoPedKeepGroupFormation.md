---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DO_PED_KEEP_GROUP_FORMATION

```c
// 0xD5EB02416EA6AA82
void _SET_DO_PED_KEEP_GROUP_FORMATION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6660",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_DO_PED_KEEP_GROUP_FORMATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> 144be3500: component 0x23 (141155200) +0x10 bit 0 = bool; coastguardsnifferdog calls it with 1 right after SET_PED_AS_GROUP_LEADER / MEMBER and before SET_PED_CAN_TELEPORT_TO_GROUP_LEADER and 0x5191; bracket unordered here, SET_D.. assumed from the run; meaning guessed"
}
```
