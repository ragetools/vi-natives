---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_SCRIPTED_PED_STATE

```c
// 0x08584BD1E6D5028F
void _CLEAR_SCRIPTED_PED_STATE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8950",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped): component +0xFF0 -> vfunc +0x18 on the active slot (byte +0x20), deletes the object at +0x18 and sets +0x20 = -1; called before CLEAR_PED_TASKS when releasing peds | third blind reading agrees: _CLEAR_SCRIPTED_PED_INTERACTION"
}
```
