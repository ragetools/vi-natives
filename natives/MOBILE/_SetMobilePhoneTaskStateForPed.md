---
ns: MOBILE
aliases: ["_SET_PED_TASK_STATE_WITH_DURATION"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_MOBILE_PHONE_TASK_STATE_FOR_PED

```c
// 0x5014CBD0304182E2
void _SET_MOBILE_PHONE_TASK_STATE_FOR_PED(Ped p0, int state, BOOL flag, float duration);
```

## Parameters
* **p0**:
* **state**:
* **flag**:
* **duration**:

## Research
```json
{
 "rva": "0x04C18380",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Finds task 0x163 in the ped's task tree, stores old state at +0x294 and new at +0x290, sets a flag from the BOOL and a timer now+duration*1000 ms at +0x2d4. Called right after _CREATE_MOBILE_PHONE_FOR_PED with states 5/9, duration -1 or 1.5. | adjudicated (A)"
}
```
