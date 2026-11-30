---
ns: PLAYER
aliases: ["_GET_STANDALONE_ACTION_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_STANDALONE_INTERACTION_ENTITY

```c
// 0x5C2CB31B3FF34ADB
Entity _GET_STANDALONE_INTERACTION_ENTITY();
```

## Return value

## Research
```json
{
 "rva": "0x04501E10",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_STANDALONE_INTERACTION_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> entity: resolves handle at player action library DAT_14a9b3e18 +0x1bc4 in an entity pool and returns a script ref; gamemodes checks DOES_ENTITY_EXIST on it. Noun kept from the earlier estimate."
}
```
