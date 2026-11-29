---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _UNREGISTER_DOOR_FLAG_CHANGED_HANDLER

```c
// 0x281B084452BF53D8
void _UNREGISTER_DOOR_FLAG_CHANGED_HANDLER(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9D60",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(64-bit door id): 0x142c16e10 -> 0x140bece60 removes the entry from list DAT_147c22a28 that adder 0x399E0B206844DDFF fills; that list is fired by FUN_142c130a0 from FUN_145504c00 while it walks 27 bits of door flags +0x34 (bit 0 locked) and finds a changed one"
}
```
