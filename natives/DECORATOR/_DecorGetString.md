---
ns: DECORATOR
confidence: rage.tools exe-behaviour
---
## _DECOR_GET_STRING

```c
// 0x3B4DC664B99D2889
int _DECOR_GET_STRING(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CDA4F0",
 "calls": 36,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, decor hash) -> int: FUN_143cda9c0 reads the decorator value through FUN_14267ea20, which accepts type 4 (FUN_140f22c20(type,4)); DECOR_SET_STRING's writer FUN_14267ea60 stores the same type 4 at +0x18 (DECOR_GET_INT uses type 3 via FUN_140f22be0); scripts compare the result with hashes; bracket DECOR_GET_INT..DECOR_IS_REGISTERED_AS_TYPE, GET_INT < GET_INT64 < GET_STRING"
}
```
