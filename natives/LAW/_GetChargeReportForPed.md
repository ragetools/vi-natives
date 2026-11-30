---
ns: LAW
aliases: ["_GET_CHARGES_FOR_PED"]
confidence: rage.tools estimate low
---
## _GET_CHARGE_REPORT_FOR_PED

```c
// 0x69AA41189543AF68
void _GET_CHARGE_REPORT_FOR_PED(Ped p0, Any p1, BOOL p2);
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
 "estimate": "LAW::_GET_CHARGE_REPORT_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves ped, takes its wanted component, picks record +0x15e0 or +0x1460 by the bool and copies it into a crime struct; robbery scripts then fill fields and pass it to REPORT_CRIME."
}
```
