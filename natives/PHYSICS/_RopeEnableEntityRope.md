---
ns: PHYSICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _ROPE_ENABLE_ENTITY_ROPE

```c
// 0xF656890D1D777DA0
void _ROPE_ENABLE_ENTITY_ROPE(Entity p0, int ropeHash, BOOL toggle);
```

## Parameters
* **p0**:
* **ropeHash**:
* **toggle**:

## Research
```json
{
 "rva": "0x04461690",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Gets or creates the entity's rope manager (144480080(entity,1)) and calls 142e7c050(rope,1,toggle) on every rope of the hash group; per-entity form of 0x1B66; discoverables passes (entity, 0x04FBEAE9, 1) | third blind reading agrees: _ROPE_ENABLE_SET_FOR_ENTITY"
}
```
