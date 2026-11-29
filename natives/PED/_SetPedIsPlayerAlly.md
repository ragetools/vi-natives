---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_IS_PLAYER_ALLY

```c
// 0x6FFAB5DFE61D6A06
void _SET_PED_IS_PLAYER_ALLY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD83D0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_IS_PLAYER_ALLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, bool): sets bit 8 of +0x4c in ped component FUN_144ef6280 and when true runs FUN_143b2c560 over a hash list; scripts set it with SET_PED_RELATIONSHIP_GROUP_HASH(rel_player_ally) on recruited peds and clear it on release, paired with vehicle twin 0xF8AF; meaning of the bit is a guess"
}
```
