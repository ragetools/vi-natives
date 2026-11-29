---
ns: OBJECT
aliases: ["_DOOR_SYSTEM_CHECK_ACTION_FLAG"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_DOOR_ENTITY_FLAG

```c
// 0x4F3FC8D791D557F4
BOOL _GET_DOOR_ENTITY_FLAG(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1970",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(door id 64-bit, flag) -> bool: FUN_143ce2af0 = door record (FUN_140686700) entity +0x2C (FUN_1454aa3e0) -> component FUN_144fbbe70(+0x9C) bitset +0x90 bit (flag); calls pass 1, 2, 4 with _GET_DOOR_FROM_HASH ids (shown as _DOOR_SYSTEM_CHECK_ACTION_FLAG in the decompiled scripts); sorts before 0x00D3's GET_DOOR_FROM_ENTITY"
}
```
