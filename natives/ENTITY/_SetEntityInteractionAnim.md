---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENTITY_INTERACTION_ANIM

```c
// 0x8414D42F14B206A7
void _SET_ENTITY_INTERACTION_ANIM(Entity p0, int slot, Hash animHash);
```

## Parameters
* **p0**:
* **slot**:
* **animHash**:

## Research
```json
{
 "rva": "0x03C13E60",
 "calls": 11,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(entity, slot<4, hash): nonzero stores the hash per slot on component 0x22 (queued if missing), 0 clears +0x8C8+slot*4; scripts set slot 1/2 after the carrying flag and beside 0xB814/0xC04F hash setters. | blind second reading: _SET_ENTITY_INTERACTION_GRIP_ANIM"
}
```
