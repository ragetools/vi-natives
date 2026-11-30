---
ns: OBJECT
aliases: ["_GET_PROJECTILE_POSITION"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_PROP_WORLD_POSITION

```c
// 0x1D4245553D40C914
BOOL _GET_PROP_WORLD_POSITION(Object p0, Vector3* outPosition);
```

## Parameters
* **p0**:
* **outPosition**:

## Return value

## Research
```json
{
 "rva": "0x04A85860",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves the object, transforms its archetype offset (+0x50/+0x54/+0x58) by the object matrix and writes the world vector; true when the object resolves. Callers test distance from it after _DOES_OBJECT_EXIST. | adjudicated (B)"
}
```
