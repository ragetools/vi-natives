---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_RENDERTARGET_HASH_OF_MAP_ENTITY

```c
// 0xC65CB2F2359E5F03
int _GET_RENDERTARGET_HASH_OF_MAP_ENTITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0C310",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(map entity id, slot) -> int: 143c21b20 resolves the map entity, then the same 14194bb90 -> 14260ddb0 table read as 0x0966; the result goes to 0xA465 for a render id; sorts after 0x0966"
}
```
