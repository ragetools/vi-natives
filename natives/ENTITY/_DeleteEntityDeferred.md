---
ns: ENTITY
aliases: ["_0x18DF83E9A16B15F6"]
confidence: rage.tools exe-ghidra-consensus
---
## _DELETE_ENTITY_DEFERRED

```c
// 0x18DF83E9A16B15F6
void _DELETE_ENTITY_DEFERRED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06F90",
 "calls": 0,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves entity ref, checks calling script like DELETE_ENTITY, then deletes per entity type (+0x30: 2 queued into a ring buffer, 3/4 freed directly); DELETE_ENTITY uses a different generic path; sits just before DELETE_ENTITY | blind second reading: _DELETE_DEFERRED_ENTITY"
}
```
