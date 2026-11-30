---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENTITY_INTERACTION_ENTITY

```c
// 0x6FE4EF4D0BD57244
void _SET_ENTITY_INTERACTION_ENTITY(Entity p0, Entity target);
```

## Parameters
* **p0**:
* **target**:

## Research
```json
{
 "rva": "0x03C13F20",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(entity, entity): resolves both, gets carriable component 0x21 of the first and stores the second's handle at +0xFD0; keysbosscleanup links a carried object to a vehicle after _SET_ENTITY_CARRYING_FLAG. | blind second reading: _SET_ENTITY_INTERACTION_LINKED_ENTITY"
}
```
