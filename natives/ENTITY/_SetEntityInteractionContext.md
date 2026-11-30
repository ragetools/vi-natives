---
ns: ENTITY
aliases: ["_SET_ENTITY_INTERACTION_ACTIVITY_HASH"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_INTERACTION_CONTEXT

```c
// 0xDA24B7485219A805
void _SET_ENTITY_INTERACTION_CONTEXT(Entity p0, Hash context);
```

## Parameters
* **p0**:
* **context**:

## Research
```json
{
 "rva": "0x03C13D30",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Stores a hash at +0xb64 of the same interaction component as the neighbour at +0xb60; call sites pass Hash like rob_bank or a mission-set hash. | third blind reading agrees: _SET_ENTITY_INTERACTION_CONTEXT"
}
```
