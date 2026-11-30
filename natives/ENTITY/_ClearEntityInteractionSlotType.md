---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_ENTITY_INTERACTION_SLOT_TYPE

```c
// 0x19438C0E76A3F5C0
void _CLEAR_ENTITY_INTERACTION_SLOT_TYPE(Entity p0, int slot);
```

## Parameters
* **p0**:
* **slot**:

## Research
```json
{
 "rva": "0x03C062E0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, slot<4): zeroes the per-slot hash +0x188+slot*4 of the +0x1e0 extension; scripts call it on the object in the player's right hand and before 0x31FE. | blind second reading: _CLEAR_ENTITY_INTERACTION_SLOT_TARGET"
}
```
