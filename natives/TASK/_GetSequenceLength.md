---
ns: TASK
confidence: rage.tools exe-behaviour
---
## _GET_SEQUENCE_LENGTH

```c
// 0xC76D69C0D24A8814
int _GET_SEQUENCE_LENGTH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BF530",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_1444f4f90(sequence id): FUN_145b26f20 maps it to a slot < 0x80 of the 0xd8-byte sequence table DAT_149e1db68, returns the popcount of its 16 non-null task pointers, -1 for a bad id; the caller waits while GET_SEQUENCE_PROGRESS(ped) <= this - 1 after CLOSE_SEQUENCE_TASK/TASK_PERFORM_SEQUENCE; GET_SEQUENCE_TASK_COUNT would sort after GET_SEQUENCE_PROGRESS"
}
```
