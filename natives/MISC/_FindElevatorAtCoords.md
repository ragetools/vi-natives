---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _FIND_ELEVATOR_AT_COORDS

```c
// 0x48E254F24539F00A
unsigned int _FIND_ELEVATOR_AT_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C18F30",
 "calls": 88,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "143c207d0 -> 1454a2b40(Vector3): walks the elevator definition table DAT_149eddcb0 and each floor position list (+0x68, 0x80 stride) for one within the threshold, returns that definition's id dword (0 if none); result feeds _INSTRUCT_ELEVATOR_TO_GO_TO_FLOOR (0x5C92) with GET_HASH_OF_THIS_SCRIPT_NAME"
}
```
