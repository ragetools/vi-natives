---
ns: PED
aliases: ["SET_MISSION_PED_TYPE"]
confidence: rage.tools estimate low
---
## _SET_MISSION_ENTITY_DIRT_PRESET

```c
// 0x895DCFB4698674C9
BOOL _SET_MISSION_ENTITY_DIRT_PRESET(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E90D90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_SET_MISSION_ENTITY_DIRT_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "needs preset < 300; looks a float up by preset in the same dirt table (per ped +0x294 bit 2) and writes it to the ped shader component +0x30 as 0xE872 does; true when found; native.cs wrapper only"
}
```
