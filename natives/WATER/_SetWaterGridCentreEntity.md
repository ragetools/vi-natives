---
ns: WATER
confidence: rage.tools estimate low
---
## _SET_WATER_GRID_CENTRE_ENTITY

```c
// 0x0FFFD09603F21411
void _SET_WATER_GRID_CENTRE_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A95320",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "WATER::_SET_WATER_GRID_CENTRE_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 144a9b250: entity pointer (140c51680) into 14a4bc000 and mode 146dc9b90 = 2 for the same grid reader 140844af0; one script passes a _TAG_GET_PED ped; pairs with 0x0FFFC (coords sorts before entity)"
}
```
