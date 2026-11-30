---
ns: ENTITY
aliases: ["_SET_ENTITY_INTERACTION_ACTION_HASH"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_INTERACTION_BLIP

```c
// 0xA91FFB6553372997
void _SET_ENTITY_INTERACTION_BLIP(Entity p0, int blip);
```

## Parameters
* **p0**:
* **blip**:

## Research
```json
{
 "rva": "0x03C13CD0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Stores an int at +0xb60 of the carriable/interaction component (created on demand, same family as TASK_CARRIABLE helpers); only call site passes a blip handle after BLIP_ADD_MODIFIER. | third blind reading agrees: _SET_ENTITY_INTERACTION_BLIP_MODIFIER"
}
```
