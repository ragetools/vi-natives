---
ns: PED
confidence: rage.tools estimate low
---
## _PUSH_PED_TEMPORARY_MOOD

```c
// 0x516322E6F37A93FD
void _PUSH_PED_TEMPORARY_MOOD(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3A80",
 "calls": 60,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_PUSH_PED_TEMPORARY_MOOD",
 "estimate_confidence": "low",
 "estimate_evidence": "pushes the hash on the same +0x1640 stack without the checks of 0x5002 and applies the record (1435ffff0); DB77 pops it; scripts pass partner ped with 0xA148B688"
}
```
