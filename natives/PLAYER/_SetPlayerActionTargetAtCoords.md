---
ns: PLAYER
aliases: ["_SET_PLAYER_ACTION_SOURCE_ENTITY"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PLAYER_ACTION_TARGET_AT_COORDS

```c
// 0x6176263D9ADFEB38
void _SET_PLAYER_ACTION_TARGET_AT_COORDS(Hash type, Vector3 coords, Any flags);
```

## Parameters
* **type**:
* **coords**:
* **flags**:

## Research
```json
{
 "rva": "0x04507B10",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "FUN_1436d8890(interaction library, hash, 16-byte position, hi, lo): skips an all-zero xyz, matches existing targets through FUN_1436d1010 shared with _CLEAR_PLAYER_ACTION_TARGET_AT_COORDS, else allocates one; scripts later clear it with the same args",
 "estimate": "PLAYER::_SET_PLAYER_ACTION_SOURCE_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash,entity,int64) -> FUN_144510fd0: FUN_1436d8890(player-action library, hash, entity, hi, lo); callers pass (0x5D040C4D, entity, 0); sorts just before w3 _SET_PLAYER_ACTION_TARGET_ENTITY"
}
```
