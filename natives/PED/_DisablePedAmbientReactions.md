---
ns: PED
confidence: rage.tools estimate low
---
## _DISABLE_PED_AMBIENT_REACTIONS

```c
// 0x4B82B05DFBDE3A99
void _DISABLE_PED_AMBIENT_REACTIONS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FE320",
 "calls": 1702,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_DISABLE_PED_AMBIENT_REACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1420f4f40(entity, flags): generic entity resolver, then the id-class 0x60000 record (FUN_144ef6280, the same pool as B178) gets flag bit 0 into +0x2C bit 31 and +0x4C bits 28/29, bit 1 into +0x38 bit 19; called with 1 when scripts take over a ped; bracket DISABLE_AMBIENT_ROAD_POPULATION..DISABLE_PLAYER_FIRING fits, meaning of the bits unread"
}
```
