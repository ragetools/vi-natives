---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _QUERY_PED_ATTACHED_IN_RIGHT_HAND

```c
// 0xE50CC3D9642FC865
BOOL _QUERY_PED_ATTACHED_IN_RIGHT_HAND(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0FFC0",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, &out) -> bool: 140b6aa90 = attach-slot lookup with slot hash 0xE4B1CF68 \"human_right_hand\", same body as 2479; between 2479 and 44A9"
}
```
