---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_GET_INCAPACITATED_PED_COUNT_IN_LIST

```c
// 0x101DC030D715D333
int _TAG_GET_INCAPACITATED_PED_COUNT_IN_LIST(Hash list, int flags);
```

## Parameters
* **list**:
* **flags**:

## Return value

## Research
```json
{
 "rva": "0x044669A0",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(list,flags) -> int: for each ped of the list counts members failing 144471370/140437210 (dead or incapacitated states); scripts compare >0 next to _TAG_GET_COUNT_OF_PEDS_IN_LIST. | third blind reading agrees: _TAG_GET_INACTIVE_PED_COUNT_IN_LIST"
}
```
