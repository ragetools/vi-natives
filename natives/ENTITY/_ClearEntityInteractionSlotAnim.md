---
ns: ENTITY
aliases: ["_CLEAR_ENTITY_INTERACTION_ANIM"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_ENTITY_INTERACTION_SLOT_ANIM

```c
// 0x71510E0E24F643D8
void _CLEAR_ENTITY_INTERACTION_SLOT_ANIM(Entity p0, int slot);
```

## Parameters
* **p0**:
* **slot**:

## Research
```json
{
 "rva": "0x03C061C0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, slot<4): zeroes +0x8c8+slot*4 of the +0x1e0 extension; scripts call it in the else branch of 0x8414D42F14B206A7(entity, slot, hash), its setter. | blind second reading: _CLEAR_ENTITY_INTERACTION_SLOT_ANIM"
}
```
