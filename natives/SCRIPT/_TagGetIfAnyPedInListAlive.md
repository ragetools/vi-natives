---
ns: SCRIPT
confidence: rage.tools exe-ghidra-adjudicated
---
## _TAG_GET_IF_ANY_PED_IN_LIST_ALIVE

```c
// 0x6E372E2F4153D4BB
BOOL _TAG_GET_IF_ANY_PED_IN_LIST_ALIVE(Hash list, int flags, BOOL p2);
```

## Parameters
* **list**:
* **flags**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466940",
 "calls": 94,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Requires list type 0x34D90761 (ped); loops over members calling the _TAG_GET_EACH_PED_IN_LIST_ALIVE core and returns true on the first that passes. B's LIST_ name sorts after 0x6F91 (item getter). | adjudicated (A)"
}
```
