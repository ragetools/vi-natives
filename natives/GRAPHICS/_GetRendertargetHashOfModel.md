---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _GET_RENDERTARGET_HASH_OF_MODEL

```c
// 0x667EB624B4425D48
int _GET_RENDERTARGET_HASH_OF_MODEL(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0C380",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(model key i64, slot) -> int: a direct 14260ddb0 read of the model render-target table (slot <= 3); wrapper beside 0xBB2B in shared, used with GET_ENTITY_MODEL"
}
```
