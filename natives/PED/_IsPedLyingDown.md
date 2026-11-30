---
ns: PED
aliases: ["_IS_PED_LYING_ON_GROUND"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_LYING_DOWN

```c
// 0xDD4463DDB0170BA1
BOOL _IS_PED_LYING_DOWN(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1020",
 "calls": 88,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Ped-state check sharing ragdoll/injured-on-ground engine code; scripts OR it with IS_PED_RAGDOLL to detect a downed ped and bail (88 sites). | third blind reading agrees: _IS_PED_LYING_DOWN"
}
```
