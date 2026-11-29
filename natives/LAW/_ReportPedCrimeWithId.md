---
ns: LAW
confidence: rage.tools estimate low
---
## _REPORT_PED_CRIME_WITH_ID

```c
// 0x034AA91DFBAF133D
Any _REPORT_PED_CRIME_WITH_ID(Entity p0, Any* p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C1B330",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "LAW::_REPORT_PED_CRIME_WITH_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, struct, id) -> i64: 143c1b870 needs struct f_1C (crime type), f_8 and a CPed at f_C, converts f_3C minutes to game time (x60000 / 1410344a0), packs the two entity handles and calls 142af4580, the record add _SET_FACTION_CRIME_FOR_ENTITY (0xBB22) also uses; scripts build the struct (type 0xDCE6E966.., coords, search radius) and pass an id from 0xCA27, for the player and a seco"
}
```
