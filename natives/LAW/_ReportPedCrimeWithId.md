---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _REPORT_PED_CRIME_WITH_ID

```c
// 0x034AA91DFBAF133D
Any _REPORT_PED_CRIME_WITH_ID(Entity p0, Any* crimeData, Any recordId);
```

## Parameters
* **p0**:
* **crimeData**:
* **recordId**:

## Return value

## Research
```json
{
 "rva": "0x03C1B330",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "143c1b870 needs a struct with crime type (f_1C), faction (f_8) and offender ped (f_C), converts f_3C minutes to game time and records it on the entity's law data under the id from 0xCA27; scripts fill law/PLAYER_PED_ID/crime hash first. | third blind reading agrees: _REPORT_CRIME_WITH_INCIDENT_ID"
}
```
