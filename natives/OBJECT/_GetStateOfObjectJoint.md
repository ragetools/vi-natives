---
ns: OBJECT
aliases: ["_GET_STATE_VALUE_OF_ENTITY_PART"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_STATE_OF_OBJECT_JOINT

```c
// 0x3667B44F0B027E92
float _GET_STATE_OF_OBJECT_JOINT(Entity p0, int boneIndex);
```

## Parameters
* **p0**:
* **boneIndex**:

## Return value

## Research
```json
{
 "rva": "0x04501ED0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, bone) -> float: resolves entity, accepts object joint types (shared with _LATCH_OBJECT_JOINT), finds the fragment joint and returns (clamped pos - min)/(max - min); script compares it with 0x2E1C and sets 0xD83F on the same joint. | blind second reading: _GET_STATE_OF_OBJECT_JOINT"
}
```
