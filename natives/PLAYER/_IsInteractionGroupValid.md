---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _IS_INTERACTION_GROUP_VALID

```c
// 0x930F936E10AE013E
BOOL _IS_INTERACTION_GROUP_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502EE0",
 "calls": 3024,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(interaction group) -> bool: FUN_140fe7210 = FUN_140fe7230(id) != 0, so the handle resolves as class 0x6fb75677 (the object 0x4C941FA2 creates); scripts test it on non-zero f_4C0[] ids before releasing them with 0xD00BBC05 and zeroing the slot; noun shared with the rest of this system"
}
```
