---
ns: PED
aliases: ["_PED_ADD_RELATIONSHIP_GROUP_ENEMY"]
confidence: rage.tools estimate low
---
## _PED_ADD_TO_RELATIONSHIP_GROUP

```c
// 0xE90E5163FC1F8EA4
void _PED_ADD_TO_RELATIONSHIP_GROUP(Ped p0, int p1, BOOL p2);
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
 "estimate": "PED::_PED_ADD_TO_RELATIONSHIP_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the hash up in the relationship-group registry DAT_14a9e9058 and calls FUN_141642390 with relation kind 5 (flag false) or 6 (flag true) for the ped, then updates the ped's component (slot 0xe). Scripts pass the player ped, a group hash and 1."
}
```
