---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_INTERACTION_ENTITY_MODEL

```c
// 0x029900C58121D059
void _ADD_INTERACTION_ENTITY_MODEL(Any model);
```

## Parameters
* **model**:

## Research
```json
{
 "rva": "0x044FBED0",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "FUN_1417b81e0 inserts a 64-bit key into a lazily allocated hash set at interaction manager 0x14a9b3e18+0x7be0; scripts pass ENTITY.GET_ENTITY_MODEL(...) or 64-bit archetype hashes. | third blind reading agrees: _ADD_MODEL_TO_INTERACTION_WHITELIST"
}
```
