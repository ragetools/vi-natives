---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _HAS_SCRIPTED_TASK_FLAG

```c
// 0xEBE966D91E204ECA
BOOL _HAS_SCRIPTED_TASK_FLAG(Ped p0, int flags);
```

## Parameters
* **p0**:
* **flags**:

## Return value

## Research
```json
{
 "rva": "0x044BF960",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_1444f4a60: ped intelligence +0x650 tree, finds task type 0x16E, true when (task+0x2f0 & mask) == mask; bankheistfinale tests masks 32768/512/65536 on a ped (same task 0xAE84 reads the state of) | blind second reading: _HAS_SCRIPTED_TASK_FLAGS_SET"
}
```
