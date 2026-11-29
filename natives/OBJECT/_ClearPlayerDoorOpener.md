---
ns: OBJECT
aliases: ["_DOOR_SYSTEM_CLEAR_FORCED_OPEN_PLAYER"]
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_DOOR_OPENER

```c
// 0x14F139BAADCF40CB
void _CLEAR_PLAYER_DOOR_OPENER(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE4E0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_CLEAR_PLAYER_DOOR_OPENER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id): 143cea760 resolves the 64-bit door id (1417ca600) and 142c17ef0 writes 0xff to record byte +0x23 (dirty bit +0x24); 1430acf50 writes the same byte from an entity player slot (1430a9dd0) when it opens the door; bracket CLEAR_PED_COMBAT_STYLE..CLOSE_DOOR"
}
```
