---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_PED_TIMED_LAW_EXEMPTION_CLEARED

```c
// 0xA3DD97FFE6B3D281
void _SET_PED_TIMED_LAW_EXEMPTION_CLEARED(Ped p0, int p1);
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
 "estimate_evidence": "143c1b760: ped component 140d01e10, hash 0 -> one derived from 140b43950/1440b12e0, then 14301c1b0 removes it from list +0x55a0 and stamps the time; inverse of 0x2353, which adds (hash, hours) to the same list."
}
```
