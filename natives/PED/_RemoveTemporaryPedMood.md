---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_TEMPORARY_PED_MOOD

```c
// 0xDB77266A4B13AB46
void _REMOVE_TEMPORARY_PED_MOOD(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD4750",
 "calls": 71,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_TEMPORARY_PED_MOOD",
 "estimate_confidence": "low",
 "estimate_evidence": "removes the hash from comp 144fa1860 stack +0x1638 (143600240) and reverts its record (143600060); scripts pass the same hashes as 0x5163 (partner ped, 0xA148B688)"
}
```
