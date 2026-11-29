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
 "estimate_evidence": "confidence:low: (coords, faction hash) -> bool: 143c1bbd0 -> 142af63c0 walks every ped of pool 0x1499ab288 and tests its law record map (144e28f80, lock 1492c73e8) with 142af09a0(map, faction, coords); every call passes 0x11CA4541 law with the player position after _HAS_ENTITY_ENTERED_FACTION_JURISDICTION; sorts after 0xB175 (IS_POINT_IN_ANY_ZONE_OF_TYPE estimate)"
}
```
