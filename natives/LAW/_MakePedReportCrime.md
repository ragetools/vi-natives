---
ns: LAW
confidence: rage.tools exe-ghidra-medium
---
## _MAKE_PED_REPORT_CRIME

```c
// 0x9D19D207FE70CF28
BOOL _MAKE_PED_REPORT_CRIME(Ped p0, Any* crimeData);
```

## Parameters
* **p0**:
* **crimeData**:

## Return value

## Research
```json
{
 "rva": "0x03E8E5D0",
 "calls": 79,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves the ped's perschar, copies flags from the struct (+0x94/+0x95/+0x9e), then hands the event to the ped's +0x40 object. Scripts fill a crime struct (f_28 crime hash e.g. crime_theft_vehicle, f_2C PLAYER_PED_ID, f_3C the ped, f_18 coords).",
 "estimate": "LAW::_MAKE_PED_REPORT_CRIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (witnessPed, crimeReport) -> bool: scripts fill type_6D86B68876FC2543 (f_2C PLAYER_PED_ID, f_3C ped, f_18 coords, f_28 0x3EBA7A37) and pass the witness ped; callee 143e9a5c0 not followed into the law system; sorts after LOG10, before NUM_CRIMES_SUPPRESSED"
}
```
