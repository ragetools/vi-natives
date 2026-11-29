---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_IS_PRIORITY_TARGET

```c
// 0xF06F288995004337
void _SET_PED_IS_PRIORITY_TARGET(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD93E0",
 "calls": 86,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_IS_PRIORITY_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): targeting component -> component slot 0xb (FUN_144f20050) +0x18 -> FUN_14136b730 writes +0x2a0/+0x2da; 86 calls on combat peds; bracket (SET_PED_IS_IGNORED_BY_AUTO_OPEN_DOORS, 0xA65A); meaning guessed"
}
```
