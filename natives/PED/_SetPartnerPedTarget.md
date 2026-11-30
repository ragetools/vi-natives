---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PARTNER_PED_TARGET

```c
// 0x4526E32722845699
BOOL _SET_PARTNER_PED_TARGET(Ped p0, Ped p1, BOOL p2);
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
 "estimate_evidence": "(ped,ped,bool)->bool: FUN_144be2610 takes the task object at +0x1dc0 of the first ped's motion component (class 0x62C05182), checks both peds, stores the second ped's pool index at +0x74 and the bool in +0x12d, returns true; one club party script pairs two perschar peds."
}
```
