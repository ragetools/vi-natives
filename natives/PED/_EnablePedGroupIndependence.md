---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _ENABLE_PED_GROUP_INDEPENDENCE

```c
// 0xAF4381759A6B481F
void _ENABLE_PED_GROUP_INDEPENDENCE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C07E90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "builds a membership key for the ped, finds its collection (as CREATE_GROUP's lookup) and removes the ped from its member list, then releases the key; called right after REMOVE_PED_FROM_GROUP in a law aftermath script | blind second reading: _ENABLE_GROUP_BEHAVIOR_FOR_PED"
}
```
