---
ns: ENTITY
aliases: ["_GET_NORMALISED_SCREEN_SIZE_OF_ENTITY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_NORMALIZED_SCREEN_SIZE_OF_ENTITY

```c
// 0x2B2BAEAC460E8369
BOOL _GET_NORMALIZED_SCREEN_SIZE_OF_ENTITY(Entity p0, Any* outSize);
```

## Parameters
* **p0**:
* **outSize**:

## Return value

## Research
```json
{
 "rva": "0x03C0BA90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Dynamic entity -> 1436aa660, the on-screen bounds code shared only with ENTITY::_DOES_SIZE_OF_ENTITY_ON_SCREEN_EXCEED; writes two floats and returns success. Caller clamps max(x,y) to 0.05..0.5. Official names spell NORMALIZED. | adjudicated (B)"
}
```
