---
ns: PHYSICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _CONSTRAIN_ENTITY_TO_ENTITY

```c
// 0xFE05D47DDFE3E5D4
int _CONSTRAIN_ENTITY_TO_ENTITY(Entity p0, Any* params);
```

## Parameters
* **p0**:
* **params**:

## Return value

## Research
```json
{
 "rva": "0x03C06880",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "struct (size word +0x70 == 0x40): other entity +8, offsets +0x18/+0x28, bone indices +0x38/+0x3c (14300ce30 bound parts), floats +0x40/+0x44; builds a type-4 constraint request into physics +0x20ba0, returns its handle (0 on failure) | third blind reading agrees: _CONSTRAIN_ENTITY"
}
```
