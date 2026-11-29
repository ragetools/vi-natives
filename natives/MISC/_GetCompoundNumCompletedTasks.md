---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_COMPOUND_NUM_COMPLETED_TASKS

```c
// 0x8FEF5D9811B475D3
unsigned int _GET_COMPOUND_NUM_COMPLETED_TASKS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C09140",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(compound hash) -> int: thunk 142afbee0 walks the record's active map (+0x80 groups, +0x88, 0xd0-byte groups of 16) and counts the items for which 142afa010 holds (counter reached its maximum, the test wave-3 _SET_TASK_OF_COMPOUND_COMPLETED uses); scripts add it to a compound score with 3AD0"
}
```
