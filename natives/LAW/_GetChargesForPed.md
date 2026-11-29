---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_CHARGES_FOR_PED

```c
// 0x69AA41189543AF68
void _GET_CHARGES_FOR_PED(Entity p0, Any* p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E84E00",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_GET_CHARGES_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, array ptr, bool): law component 14053c150 list +0x1460 or +0x15e0 by the bool, copied out by 143014410; robbery scripts near REPORT_CRIME"
}
```
