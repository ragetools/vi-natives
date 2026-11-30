---
ns: OBJECT
aliases: ["_HAS_ENTITY_FRAGMENT_PART_BROKEN"]
confidence: rage.tools exe-ghidra-consensus
---
## _HAS_ENTITY_OBJECT_JOINT

```c
// 0x36281907A619C964
BOOL _HAS_ENTITY_OBJECT_JOINT(Entity p0, int boneIndex);
```

## Parameters
* **p0**:
* **boneIndex**:

## Return value

## Research
```json
{
 "rva": "0x04502670",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, bone) -> bool: resolves entity, object-joint types only, index < fragment type +0x1d4, true when the fragment joint for that bone exists; scripts check it after _DOES_ENTITY_SUPPORT_OBJECT_JOINTS and before setting joint values. | blind second reading: _HAS_OBJECT_JOINT"
}
```
