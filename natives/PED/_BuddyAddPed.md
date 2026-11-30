---
ns: PED
aliases: ["_BLOCK_PED_REACTIONS_TO_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _BUDDY_ADD_PED

```c
// 0xCB3636BCC4F7AAC1
void _BUDDY_ADD_PED(Ped p0, Ped otherPed);
```

## Parameters
* **p0**:
* **otherPed**:

## Research
```json
{
 "rva": "0x04BC6FA0",
 "calls": 116,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "stores otherPed's handle in the first free of the 8 slots +0x6A4 (count +0x6C4) of the ped component _SET_BUDDY_STATE uses; 0x00D2 clears the list and 0x8453 removes one; scripts pass a perschar ped first | blind second reading: _BUDDY_ADD_PED"
}
```
