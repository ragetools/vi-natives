---
ns: LAW
confidence: rage.tools estimate low
---
## _MAKE_PED_REPORT_CRIME

```c
// 0x9D19D207FE70CF28
BOOL _MAKE_PED_REPORT_CRIME(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8E5D0",
 "calls": 79,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_MAKE_PED_REPORT_CRIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (witnessPed, crimeReport) -> bool: scripts fill type_6D86B68876FC2543 (f_2C PLAYER_PED_ID, f_3C ped, f_18 coords, f_28 0x3EBA7A37) and pass the witness ped; callee 143e9a5c0 not followed into the law system; sorts after LOG10, before NUM_CRIMES_SUPPRESSED"
}
```
