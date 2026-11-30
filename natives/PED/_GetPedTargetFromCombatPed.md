---
ns: PED
aliases: ["_GET_PED_TASK_TARGET_ENTITY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_PED_TARGET_FROM_COMBAT_PED

```c
// 0xBE6D5ABED21E81D5
Entity _GET_PED_TARGET_FROM_COMBAT_PED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BF380",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "Ped task 0x10A (tree +0x650): resolves its target entity handle +0x128 into the 2-cell result, else a component lookup gated by the bool; scripts AND it with 0x715B and send a Combat event when it equals a vehicle. Official name and signature fit. | adjudicated (B)"
}
```
