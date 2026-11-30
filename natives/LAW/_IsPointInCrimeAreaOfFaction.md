---
ns: LAW
confidence: rage.tools estimate low
---
## _IS_POINT_IN_CRIME_AREA_OF_FACTION

```c
// 0x81FC72D73621E286
BOOL _IS_POINT_IN_CRIME_AREA_OF_FACTION(Vector3 p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1B1C0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_IS_POINT_IN_CRIME_AREA_OF_FACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1bbd0 -> 142af63c0 walks pool 0x1499ab288 and tests each law record map (144e28f80, lock 1492c73e8) with 142af09a0(map, faction, coords); scripts pass the player's coords and the \"law\" hash."
}
```
