---
ns: PED
confidence: rage.tools estimate low
---
## _PED_ADD_RELATIONSHIP_GROUP_ENEMY

```c
// 0xE90E5163FC1F8EA4
void _PED_ADD_RELATIONSHIP_GROUP_ENEMY(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD2CE0",
 "calls": 13,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_PED_ADD_RELATIONSHIP_GROUP_ENEMY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped, group hash, bool -> FUN_144be6600: looks the group up in the relationship-group registry DAT_14a9e9058 and calls FUN_1424d1610 or FUN_1424d1640 (FUN_141642390 with relation kind 5, or 6 when the bool is set) for this ped, then notifies; script call (PLAYER_PED_ID, group, 1); kinds 5/6 assumed hostile"
}
```
