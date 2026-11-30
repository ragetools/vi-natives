---
ns: ENTITY
aliases: ["_0x31FE5F2E6D38E5A1"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_ENTITY_INTERACTION_TYPE

```c
// 0x31FE5F2E6D38E5A1
void _CLEAR_ENTITY_INTERACTION_TYPE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06340",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(entity): zeroes hash +0x888 of the +0x1e0 extension and clears bit 13 of component flags +0x180, firing its change callback. Scripts call it after _UNREGISTER_STANDALONE_INTERACTION and before _REMOVE_ENTITY_TAG. | blind second reading: _CLEAR_ENTITY_INTERACTION_STATE"
}
```
