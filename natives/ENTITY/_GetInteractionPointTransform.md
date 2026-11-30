---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _GET_INTERACTION_POINT_TRANSFORM

```c
// 0x90764633157666D2
BOOL _GET_INTERACTION_POINT_TRANSFORM(Entity p0, Hash pointHash, Vector3* outPosition, Vector3* outRotation, BOOL worldSpace);
```

## Parameters
* **p0**:
* **pointHash**:
* **outPosition**:
* **outRotation**:
* **worldSpace**:

## Return value

## Research
```json
{
 "rva": "0x03C0AFE0",
 "calls": 8,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "143c2ece0: same archetype-extension point lookup as 0x2990; computes a position and a direction/rotation vector, transformed to world space when the bool is set. Used together with 0x2990 in shared.cs. | blind second reading: _GET_INTERACTION_POINT_TRANSFORM"
}
```
