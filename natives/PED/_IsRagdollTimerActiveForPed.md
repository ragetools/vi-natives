---
ns: PED
aliases: ["_IS_PRISONER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_RAGDOLL_TIMER_ACTIVE_FOR_PED

```c
// 0x65E43BCA5614451F
BOOL _IS_RAGDOLL_TIMER_ACTIVE_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2070",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns game time <= a timestamp field (+0x198) in the ped's data. Script ORs it with IS_PED_ON_VEHICLE before setting a decorator timer. Field meaning guessed. | third blind reading agrees: _IS_PUSH_TIMER_ACTIVE_FOR_PED"
}
```
