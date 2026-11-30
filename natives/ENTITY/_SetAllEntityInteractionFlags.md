---
ns: ENTITY
aliases: ["_SET_ATTACHMENT_FLAGS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ALL_ENTITY_INTERACTION_FLAGS

```c
// 0x58B21C715DBFC527
void _SET_ALL_ENTITY_INTERACTION_FLAGS(Entity p0, Any flags);
```

## Parameters
* **p0**:
* **flags**:

## Research
```json
{
 "rva": "0x03C122B0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, 64-bit): reads a 60-bit flag word (144fa4df0) and writes flags & 0x0FFFFFFFFFFFFFFF via 142ff2300 when different; scripts pass 0x800000000 or 0x440380 on props/vehicles next to _SET_ENTITY_CARRYING_FLAG. Noun guessed. | third blind reading agrees: _SET_ALLOW_ENTITY_INTERACTION_FLAGS"
}
```
