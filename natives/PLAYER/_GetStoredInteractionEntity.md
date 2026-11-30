---
ns: PLAYER
aliases: ["_GET_STOLEN_VEHICLE_OF_ACTION"]
confidence: rage.tools estimate low
---
## _GET_STORED_INTERACTION_ENTITY

```c
// 0xD17899AA468EB30F
Entity _GET_STORED_INTERACTION_ENTITY();
```

## Return value

## Research
```json
{
 "rva": "0x04501F40",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_STORED_INTERACTION_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> entity: takes the first present of actions 0x047008ED/0xE7298C29/0x1A3D21D8 in the player action library and returns its entity (+0x58 handle); gamemodes tests IS_ENTITY_A_VEHICLE and bike model on it."
}
```
