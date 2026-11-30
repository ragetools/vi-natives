---
ns: GRAPHICS
aliases: ["_TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY_BONE"]
confidence: rage.tools exe-ghidra-medium
---
## _START_PARTICLE_FX_NON_LOOPED_ON_ENTITY_BONE

```c
// 0x57CE79C1E5D77DA6
int _START_PARTICLE_FX_NON_LOOPED_ON_ENTITY_BONE(int p0, Entity p1, int p2, Vector3 p3, Vector3 p4, float p5, BOOL p6, BOOL p7, BOOL p8, BOOL p9, int p10);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:

## Return value

## Research
```json
{
 "rva": "0x03C17950",
 "calls": 10,
 "arg_cells": 14,
 "return_cells": 1,
 "evidence": "Non-looped trigger on an entity bone (name, entity, bone, offset, rot, scale, axis bools), GTA V official START_PARTICLE_FX_NON_LOOPED_ON_ENTITY_BONE shape; placement in the Trigger* run matches its C++ TriggerPtFx* name, right after the AT_COORD sibling 0xAEF2 used beside it."
}
```
