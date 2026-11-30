---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_BROKEN_DOOR

```c
// 0xDD4AA653EA2F8271
BOOL _IS_BROKEN_DOOR(Any doorId);
```

## Parameters
* **doorId**:

## Return value

## Research
```json
{
 "rva": "0x03CD3A80",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Door record flags+0x34 & 0x280000 == 0x80000; scripts check it next to _IS_DOOR_OPEN/IS_DOOR_CLOSED and fail or advance a door step when set; adjective guessed | third blind reading agrees: _IS_BROKEN_DOOR"
}
```
