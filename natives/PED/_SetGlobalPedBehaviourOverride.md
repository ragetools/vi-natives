---
ns: PED
aliases: ["_SET_GLOBAL_AMBIENT_PEDS_FLAG_THIS_FRAME"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_GLOBAL_PED_BEHAVIOUR_OVERRIDE

```c
// 0x90274C7480ABFF2E
void _SET_GLOBAL_PED_BEHAVIOUR_OVERRIDE(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x04BD6F00",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Stub-like setter: stores one bool in a global byte (0x149e40a60). 37 sites, set to 1 in mission phases, one right after SET_ALL_RANDOM_PEDS_FLEE_THIS_FRAME. Only the shape is known. | third blind reading agrees: _SET_GLOBAL_PED_FLEE_OVERRIDE"
}
```
