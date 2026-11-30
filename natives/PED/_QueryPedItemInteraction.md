---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _QUERY_PED_ITEM_INTERACTION

```c
// 0x44A9F41AFDE31DED
void _QUERY_PED_ITEM_INTERACTION(Entity p0, Any* outData);
```

## Parameters
* **p0**:
* **outData**:

## Research
```json
{
 "rva": "0x03C10030",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "ped component 1450da490 copies +0xc00, the target entity from +0xbb0, +0xc0c and a 5-way state (+0xbd0) into the out struct; scripts call it on PLAYER_PED_ID and read the interaction entity from fields 4/5 | blind second reading: _QUERY_PED_INTERACTION_TARGET"
}
```
