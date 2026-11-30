---
ns: OBJECT
confidence: rage.tools exe-ghidra-medium
---
## _SNAP_OBJECT_JOINT_TO_RATIO

```c
// 0xE0D1FF3D2AB4AA5C
void _SNAP_OBJECT_JOINT_TO_RATIO(Entity p0, int boneIndex, float ratio);
```

## Parameters
* **p0**:
* **boneIndex**:
* **ratio**:

## Research
```json
{
 "rva": "0x04509170",
 "calls": 190,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "FUN_14450f720: resolves the entity, checks the joint by bone index, FUN_140b388f0(e,joint,ratio,1,0) sets the joint target and queues the entity for a pose update. Scripts pass a safe_door bone and 1.0/0, next to _LATCH_OBJECT_JOINT/_UNLATCH_OBJECT_JOINT.",
 "estimate": "OBJECT::_SNAP_OBJECT_JOINT_TO_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, joint index, float) FUN_140b388f0(e,joint,f,1,0) sets the joint target and rebuilds the pose at once; noun matches shipped _UNLATCH_OBJECT_JOINT, sorts SIMULATE_PLAYER_INPUT_GAIT.._SPECIAL_ABILITY_SET_ACTIVATE; the verb SNAP is still a guess"
}
```
