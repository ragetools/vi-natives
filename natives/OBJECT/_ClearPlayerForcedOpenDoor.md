---
ns: OBJECT
aliases: ["_DOOR_SYSTEM_CLEAR_FORCED_OPEN_PLAYER", "_CLEAR_PLAYER_DOOR_OPENER"]
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_PLAYER_FORCED_OPEN_DOOR

```c
// 0x14F139BAADCF40CB
void _CLEAR_PLAYER_FORCED_OPEN_DOOR(Any* door);
```

## Parameters
* **door**:

## Research
```json
{
 "rva": "0x03CCE4E0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143cea760 resolves the door id (1417ca600, shared with _CLOSE_DOOR) and writes 0xff (no player) to record byte +0x23, marking it dirty; modpapi calls it _DOOR_SYSTEM_CLEAR_FORCED_OPEN_PLAYER. Scripts follow _CLEAR_DOOR_FLAGS_REQUEST.",
 "estimate": "OBJECT::_CLEAR_PLAYER_DOOR_OPENER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id): 143cea760 resolves the 64-bit door id (1417ca600) and 142c17ef0 writes 0xff to record byte +0x23 (dirty bit +0x24); 1430acf50 writes the same byte from an entity player slot (1430a9dd0) when it opens the door; bracket CLEAR_PED_COMBAT_STYLE..CLOSE_DOOR"
}
```
