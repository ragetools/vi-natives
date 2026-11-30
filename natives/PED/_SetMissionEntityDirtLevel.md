---
ns: PED
aliases: ["SET_MISSION_PED_STATE"]
confidence: rage.tools estimate low
---
## _SET_MISSION_ENTITY_DIRT_LEVEL

```c
// 0xE87223F8BC3B8547
BOOL _SET_MISSION_ENTITY_DIRT_LEVEL(Ped p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E90D20",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_SET_MISSION_ENTITY_DIRT_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "needs zone < 8 and level < 12; looks the float for zone*12+level up in the table the PERSCHAR dirt natives use (per ped +0x294 bit 2) and writes it to the ped shader component +0x30; true when found; native.cs wrapper only"
}
```
