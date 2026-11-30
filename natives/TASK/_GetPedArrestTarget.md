---
ns: TASK
aliases: ["_GET_PED_ARRESTING_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_PED_ARREST_TARGET

```c
// 0x20B4D7A044EE231D
Ped _GET_PED_ARREST_TARGET(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BF280",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "Stub: the handler resolves the ped and ignores it; FUN_141288090 zeroes the 2-cell result, so it always returns no entity. criminalfail compares it with a tagged ped before TASK_ARREST_PED(ped, thatPed). | blind second reading: _GET_PED_ARREST_TARGET"
}
```
