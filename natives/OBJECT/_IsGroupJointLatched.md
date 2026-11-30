---
ns: OBJECT
aliases: ["_IS_GROUP_OF_ENTITY_INTACT"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_GROUP_JOINT_LATCHED

```c
// 0xC7AE675388554FF1
BOOL _IS_GROUP_JOINT_LATCHED(Entity p0, int boneIndex);
```

## Parameters
* **p0**:
* **boneIndex**:

## Return value

## Research
```json
{
 "rva": "0x04502CD0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "entity+bone validated by the _LATCH_OBJECT_JOINT helper; true when the frag group exists (FUN_144e25490) and FUN_144e25570 is false; all 3 scripts call _UNLATCH_OBJECT_JOINT(entity,bone) when it is true",
 "estimate": "PLAYER::_IS_GROUP_OF_ENTITY_INTACT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bone index) -> bool: FUN_144515bd0 -> FUN_144e25430: true when the fragment part exists (FUN_144e25490) and FUN_144e25570 is false; sibling of 0x6289"
}
```
