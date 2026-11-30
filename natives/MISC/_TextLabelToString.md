---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _TEXT_LABEL_TO_STRING

```c
// 0x1DB1E7D1420C2FDB
Any _TEXT_LABEL_TO_STRING(Any* p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E928F0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(char* label, size) -> string: strlen, then FUN_1406b19e0 builds a managed string (the size cell is unused); native.cs pairs it with 0x05F3 for sizes 8 and 64; last of the MISC run after SUPPRESS_CRIME_THIS_FRAME (NETWORK_SET_SCRIPT_IS_SAFE_FOR_NETWORK_GAME just after it is out of order)"
}
```
