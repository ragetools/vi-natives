---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_ENTITY_NOTICED_BY_PLAYER

```c
// 0x4D5F7DEC800379F1
void _SET_ENTITY_NOTICED_BY_PLAYER(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506ED0",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_ENTITY_NOTICED_BY_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, entity CEntity 0xB1389614) -> FUN_144511ad0 (disassembly): player ped via FUN_1404b0330, builds an event object (vtable 0x1466e4b68, FUN_140a51600 stores the entity) and posts it to the player ped with FUN_143532990(ped id, event, 9, 0); 0xB4C0 posts the same event class; calls pass GET_PLAYER_INDEX() and a ped just given SET_PED_CONFIG_FLAG 98; what the event means is a g"
}
```
