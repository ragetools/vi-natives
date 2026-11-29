---
ns: DECORATOR
confidence: rage.tools exe-behaviour
---
## _DECOR_GET_INT64

```c
// 0x6B9D823F6721FBB8
Any _DECOR_GET_INT64(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CDA490",
 "calls": 275,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, decor hash) -> 8-byte value: same path as DECOR_GET_INT (entity -> decor extension DAT_149dc6254 -> FUN_14198c9e0 by name) but reader FUN_145cbfd30 checks decor type 7 and copies the qword at +0x18 (GET_INT checks type 3, dword); the writer of type 7 is 0xC7E1919B2766AE15 (FUN_14267ed90->FUN_145cbfd70); scripts AND the result with 64-bit masks (0x2000000000800, 0x41000000200); sorts betwe"
}
```
