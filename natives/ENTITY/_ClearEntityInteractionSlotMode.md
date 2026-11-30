---
ns: ENTITY
aliases: ["_CLEAR_ENTITY_INTERACTION_MODE"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_ENTITY_INTERACTION_SLOT_MODE

```c
// 0x5F1BAD05D88F4B02
void _CLEAR_ENTITY_INTERACTION_SLOT_MODE(Entity p0, int slot);
```

## Parameters
* **p0**:
* **slot**:

## Research
```json
{
 "rva": "0x03C06220",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, slot<4): zeroes +0x70+slot*4 of the +0x1e0 extension; called with slot 0 on the vehicle a ped stops using. | blind second reading: _CLEAR_ENTITY_INTERACTION_SLOT_HIGHLIGHT"
}
```
