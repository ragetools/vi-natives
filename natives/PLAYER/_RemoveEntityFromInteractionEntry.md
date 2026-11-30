---
ns: PLAYER
aliases: ["_REMOVE_ENTITY_FROM_DATA_RECORD"]
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_FROM_INTERACTION_ENTRY

```c
// 0xEA6D46237CA963C7
BOOL _REMOVE_ENTITY_FROM_INTERACTION_ENTRY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04505600",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_REMOVE_ENTITY_FROM_INTERACTION_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144513270 binary-searches records 0x149e44d98 (the 0x0E60 ids) for the id, FUN_141d06110 takes the entity out of its list, returns a bool; scripts pass the stored 0x0E60 id."
}
```
