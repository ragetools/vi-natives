---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_OBJECT_FROM_DOOR_HASH

```c
// 0x99F2649F4A35382E
Entity _GET_OBJECT_FROM_DOOR_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3160",
 "calls": 701,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "int arg -> hash map DAT_147c22890 (u32 -> u64 door id) -> door record (FUN_14135ee10/FUN_140686700) -> entity at record+0x2C -> script handle (FUN_1402a6520), returns Entity (2 cells); scripts call it and B8F4 (same int -> door id, fed to IS_DOOR_CLOSED as doorHash) with the same literal, then IS_ENTITY_ON_SCREEN/GET_ENTITY_COORDS on the result; 0xCE5A at 0x3CD3440 is the u64-id variant"
}
```
