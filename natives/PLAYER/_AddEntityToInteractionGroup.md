---
ns: PLAYER
aliases: ["_ADD_ENTITY_TO_SCRIPT_SET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_ENTITY_TO_INTERACTION_GROUP

```c
// 0x9280FD4026166EFA
BOOL _ADD_ENTITY_TO_INTERACTION_GROUP(Entity p0, int group);
```

## Parameters
* **p0**:
* **group**:

## Return value

## Research
```json
{
 "rva": "0x044FBD50",
 "calls": 228,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Binary-searches the group table by id, adds the entity via a virtual call and returns success; callers pass tagged peds and the id from REGISTER_INTERACTION_GROUP_FROM_STRUCT. | third blind reading agrees: _ADD_ENTITY_TO_INTERACTION_GROUP"
}
```
