---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_TEMPORARY_PED_MOOD

```c
// 0xDB77266A4B13AB46
void _REMOVE_TEMPORARY_PED_MOOD(Entity p0, unsigned int p1);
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
 "estimate_evidence": "confidence:low: ped, hash -> FUN_144be54c0: removes the hash from the FUN_144fa1860 stack at +0x1638 (FUN_143600240) and reverts it (FUN_143600060); scripts call it with the hashes 0x516322E6F37A93FD pushed (0x81038CCA...); sorts below _REQUEST_PED_EMOTIONAL_PRESET"
}
```
