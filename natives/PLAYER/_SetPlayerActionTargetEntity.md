---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_TARGET_ENTITY

```c
// 0x6462C1BE6BD5B700
void _SET_PLAYER_ACTION_TARGET_ENTITY(unsigned int p0, Entity p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04507B70",
 "calls": 17,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_TARGET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, entity CEntity, int64) -> FUN_144510f50: resolves the entity (FUN_140350170) and calls FUN_1436d6690(DAT_14a9b3e18 interaction manager, hash, entity, hi, lo); hashes 0x5D040C4D/0xF0A64772/0x35BF351F/0x3D2C2C78 with vehicles and volumes; the hash is a manager key, not an interaction handle; sorts after the PROMPT setters and before 0xDE8B"
}
```
