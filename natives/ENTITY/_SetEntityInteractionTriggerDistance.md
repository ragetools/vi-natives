---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENTITY_INTERACTION_TRIGGER_DISTANCE

```c
// 0x4773360D08FBE3F7
void _SET_ENTITY_INTERACTION_TRIGGER_DISTANCE(Entity p0, int slot, float distance);
```

## Parameters
* **p0**:
* **slot**:
* **distance**:

## Research
```json
{
 "rva": "0x03C14250",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Dynamic entity, slot<4: stores a float at +0xa8+slot*4 of component 0x22 (negative resets); scripts pass slot 2 with 0.75, 2.0, 2.5, 20.0 on props right after enabling interaction slots. | blind second reading: _SET_ENTITY_INTERACTION_TRIGGER_RADIUS"
}
```
