---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_PED_TIMED_LAW_EXEMPTION_CLEARED

```c
// 0xA3DD97FFE6B3D281
void _SET_PED_TIMED_LAW_EXEMPTION_CLEARED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1B400",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_PED_TIMED_LAW_EXEMPTION_CLEARED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash): 143c1b760 gets ped component 140d01e10, hash 0 -> derived from 140b43950/1440b12e0, then 14301c1b0 removes the hash from list +0x55a0 and notifies 144f3aef0; the inverse of 0x2353 (same chain, 14301c240 adds with a time); what the list exempts is a guess"
}
```
