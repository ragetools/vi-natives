---
ns: ENTITY
aliases: ["_IS_ANY_SHOT_NEAR_COORDS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ANY_ENTITY_NEAR_POINT

```c
// 0x059C049A71EF20F0
BOOL _IS_ANY_ENTITY_NEAR_POINT(int entityType, Vector3 coords, float radius);
```

## Parameters
* **entityType**:
* **coords**:
* **radius**:

## Return value

## Research
```json
{
 "rva": "0x03C0D6A0",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Type, point, radius copied to a 4-lane radius vector and passed to a spatial test. Scripts call it with type 1, a point ahead of the player and 2.0 for a clearance check. Generic form of IS_ANY_*_NEAR_POINT. | third blind reading agrees: _IS_ANY_ENTITY_OF_TYPE_NEAR_POINT"
}
```
