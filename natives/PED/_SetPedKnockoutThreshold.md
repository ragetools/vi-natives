---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_KNOCKOUT_THRESHOLD

```c
// 0xEBAC1F71D1A4A2E0
void _SET_PED_KNOCKOUT_THRESHOLD(Ped p0, int value);
```

## Parameters
* **p0**:
* **value**:

## Research
```json
{
 "rva": "0x04BD9660",
 "calls": 44,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,int<=2000): FUN_144be0d30 stores the int at +0x120 of the incapacitation component 0x15 config (created when missing); scripts set 1 right after TASK_KNOCKED_OUT/_TASK_KNOCKED_OUT_SET_DURATION and 0 in combat setup. | blind second reading: _SET_PED_KNOCKOUT_THRESHOLD"
}
```
