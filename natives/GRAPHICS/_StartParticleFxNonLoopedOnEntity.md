---
ns: GRAPHICS
aliases: ["_TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY"]
confidence: rage.tools exe-ghidra-medium
---
## _START_PARTICLE_FX_NON_LOOPED_ON_ENTITY

```c
// 0xECCBF9DEA3198DF7
int _START_PARTICLE_FX_NON_LOOPED_ON_ENTITY(int p0, Entity p1, Vector3 p2, Vector3 p3, float p4, BOOL p5, BOOL p6, BOOL p7, BOOL p8, int p9);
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

## Return value

## Research
```json
{
 "rva": "0x03C17A30",
 "calls": 11,
 "arg_cells": 13,
 "return_cells": 1,
 "evidence": "Entity form of 57CE (shared core 143c220e0/1429849e0): name, entity, offset, rot, scale, axis bools; GTA V official START_PARTICLE_FX_NON_LOOPED_ON_ENTITY shape. Sits in the Trigger* run (C++ TriggerPtFx*), OnEntityBone before OnEntity by the prefix rule."
}
```
