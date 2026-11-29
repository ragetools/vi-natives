---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_OUTFIT_FOR_BODY_TYPE_FROM_KIT

```c
// 0x3917CCB414B4228D
Any _REQUEST_OUTFIT_FOR_BODY_TYPE_FROM_KIT(int p0, int p1, int p2, BOOL p3, Any p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E8F500",
 "calls": 3,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(body 0/1, kit hash, kit item hash, bool, cancel token, caller line) -> Task: body < 2, kit from the kit table DAT_14ab566c0 (140065fb0), item from its 0xb8-byte entries with parent fallback (143e479e0), key 141a67930, bool sets key byte +0xa = 0xf, queued under lock 0x1498f77a8 in map 0x1498f77e8 like _REQUEST_OUTFIT_FROM_PED; native.cs falls back to it after 0xAAB1 with the same (f_28, f_2C) and"
}
```
