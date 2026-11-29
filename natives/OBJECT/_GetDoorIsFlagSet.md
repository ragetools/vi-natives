---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_DOOR_IS_FLAG_SET

```c
// 0x582304C39FD40485
BOOL _GET_DOOR_IS_FLAG_SET(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1B50",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(door id, flag) -> bool: FUN_140686700 door record, FUN_1430aa960 tests the flag's bit in dword +0x38 (flag value mapped to a bit index, 0x1D invalid); scripts pair it with _SET_DOOR_FLAG (0xE7B4) on the same flag (32, 32768); sorts after _GET_DOOR_FROM_HASH so it cannot be _GET_DOOR_FLAG"
}
```
