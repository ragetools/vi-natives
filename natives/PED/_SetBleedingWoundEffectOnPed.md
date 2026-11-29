---
ns: PED
aliases: ["_SET_PED_ACTIVATE_WOUND_EFFECT"]
confidence: rage.tools exe-behaviour-medium
---
## _SET_BLEEDING_WOUND_EFFECT_ON_PED

```c
// 0x18E46995002AB260
void _SET_BLEEDING_WOUND_EFFECT_ON_PED(Entity p0, int p1, int p2, Vector3 p3, Vector3 p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04BD5A60",
 "calls": 6,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "(ped, int, bone, vec3, vec3, float 0..1) -> 144be3ab0: rejects intensity outside [0,1], 142b839a0, 141746af0(ped, intensity), 142b83a60(id, intensity > 0); callers pass bone ids 7966/14412 and follow with _UPDATE_PED_WOUND_EFFECT (the RDR2 _SET_PED_ACTIVATE_WOUND_EFFECT reading); must sort SET_A..SET_BLOCK, so the word before WOUND is forced"
}
```
