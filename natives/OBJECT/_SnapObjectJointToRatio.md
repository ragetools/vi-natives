---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SNAP_OBJECT_JOINT_TO_RATIO

```c
// 0xE0D1FF3D2AB4AA5C
void _SNAP_OBJECT_JOINT_TO_RATIO(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04509170",
 "calls": 190,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SNAP_OBJECT_JOINT_TO_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, joint index, float) FUN_140b388f0(e,joint,f,1,0) sets the joint target and rebuilds the pose at once; noun matches shipped _UNLATCH_OBJECT_JOINT, sorts SIMULATE_PLAYER_INPUT_GAIT.._SPECIAL_ABILITY_SET_ACTIVATE; the verb SNAP is still a guess"
}
```
