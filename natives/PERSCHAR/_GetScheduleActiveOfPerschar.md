---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-consensus
---
## _GET_SCHEDULE_ACTIVE_OF_PERSCHAR

```c
// 0x50D6F38557EDF141
BOOL _GET_SCHEDULE_ACTIVE_OF_PERSCHAR(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE5F0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "True when the perschar handle resolves and the gate shared with _GET_SCHEDULE_CURRENT_ENTRY_OF_PERSCHAR is false (no script override at info +0x120); scripts use it before reading the current schedule entry position. | blind second reading: _GET_SCHEDULE_ACTIVE_OF_PERSCHAR"
}
```
