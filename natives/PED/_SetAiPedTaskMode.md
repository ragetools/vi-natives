---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_AI_PED_TASK_MODE

```c
// 0x2B88CDD863B13AF6
void _SET_AI_PED_TASK_MODE(Ped p0, int mode);
```

## Parameters
* **p0**:
* **mode**:

## Research
```json
{
 "rva": "0x04A8DD60",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, int 0..4) ped component 14282f270 object +0x1c8 = value (142aa4240), +0x58 |= 4; scripts set 4 while GET_SCRIPT_TASK_STATUS(ped, 199) is 0/1 and 2/3 elsewhere | blind second reading: _SET_AI_TASK_STATE_FOR_PED"
}
```
