---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_OUTFIT_HASH_FOR_BODY_TYPE

```c
// 0xAC4EF8F92E5C040C
Any _REQUEST_OUTFIT_HASH_FOR_BODY_TYPE(int p0, int p1, BOOL p2, Any p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03E8F6B0",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(body 0/1, outfit hash, bool, cancel token, caller line) -> Task: body < 2, outfit from the outfit table DAT_14ab56730 (143e479a0 -> 143e22fc0), key 141a678a0, bool sets key byte +0xa = 0xf, queued in map 0x1498f77d8 (the kit requests use 0x1498f77e8); native.cs calls it with the same f_38/f_28 fields as 0x3917; after _REQUEST_OUTFIT_FROM_PED"
}
```
