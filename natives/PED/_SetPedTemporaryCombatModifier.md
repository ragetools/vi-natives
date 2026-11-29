---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_TEMPORARY_COMBAT_MODIFIER

```c
// 0x7C3F6121E0BB481D
void _SET_PED_TEMPORARY_COMBAT_MODIFIER(Entity p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD8710",
 "calls": 29,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_TEMPORARY_COMBAT_MODIFIER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, float>0, int ms): FUN_141b9c450 on component 0x2000f +0x10a0 stores the float at +0x578 and game timer + ms at +0x57c (a value with an expiry); scripts pass 0.1..90 for 1000..15000 ms, Jason 90 / Lucia 60; sorts after 0xAAB2"
}
```
