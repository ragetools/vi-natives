---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_PED_TRAIT

```c
// 0x2FCC5740A93ADE31
void _REMOVE_PED_TRAIT(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD4630",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_PED_TRAIT",
 "estimate_confidence": "low",
 "estimate_evidence": "perception comp 144ef6280: removes the hash from list +0x148 (count +0x150), then clears it from the 4 slots (+0x148/+0x160/+0x178/+400) of another comp and resets its values"
}
```
