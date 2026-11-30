---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _UNBLOCK_PED_FLEE_TASK

```c
// 0xEDF5173E2EC6C616
void _UNBLOCK_PED_FLEE_TASK(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB5D0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Under the ped's decision component lock (+0x300) finds its flee task (helper shared with ADD_FLEE_TARGET_PED) and clears bit 31 of +0x7b8; scripts call it before SET_PED_FLEE_ATTRIBUTES | third blind reading agrees: _UNBLOCK_PED_FLEE"
}
```
