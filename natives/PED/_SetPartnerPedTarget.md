---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PARTNER_PED_TARGET

```c
// 0x4526E32722845699
BOOL _SET_PARTNER_PED_TARGET(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BD77A0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "PED::_SET_PARTNER_PED_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,ped,bool)->bool: FUN_144be2610 -> ped move component FUN_144d9f7c0 +0x1dc0 task object checked as class 0x62C05182 (unresolved) by FUN_142fd9660; FUN_142fd96a0 needs both peds valid and state +0x58 in 3..4, stores the second ped's pool index at +0x74, flags +0x12d (bool<<3 | 4) and the time at +0x78, returns true; one call (clublaunchparty, two tagged peds, 1); must sort befor"
}
```
