---
ns: PED
confidence: rage.tools estimate low
---
## _PUSH_PED_TEMPORARY_MOOD

```c
// 0x516322E6F37A93FD
void _PUSH_PED_TEMPORARY_MOOD(Entity p0, unsigned int p1);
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
 "estimate_evidence": "confidence:low: ped, hash -> FUN_144be5d80: component FUN_144fa1860 pushes the hash on a bounded stack (+0x1640, count +0x163c, capacity +0x1638) and applies the data record found by hash in DAT_14a9e8908+0x500 (FUN_1435ffff0); 0xDB77266A4B13AB46 removes it; the noun mood is not confirmed"
}
```
