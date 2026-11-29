---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_EACH_PED_IN_LIST_ALIVE

```c
// 0xC7B5F53167C01BB2
BOOL _TAG_GET_EACH_PED_IN_LIST_ALIVE(unsigned int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466620",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(list, flags, bool) -> bool: 144476ed0 needs a ped list (1417b9080, type 0x34D90761) and returns true only if every member passes 144471150 (the _TAG_IS_VALID ped check 140437210, flags 1024); all-members form of 0x6E37 (any); word forced between shipped _TAG_GET_COUNT_OF_PEDS_IN_LIST and _TAG_GET_HASHES_OF_LIST_IN_SCOPE_WITH_FILTER"
}
```
