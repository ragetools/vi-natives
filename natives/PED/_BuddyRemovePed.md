---
ns: PED
aliases: ["_CALM_PED_TOWARDS_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _BUDDY_REMOVE_PED

```c
// 0x8453F121B238CB53
void _BUDDY_REMOVE_PED(Ped p0, Ped otherPed);
```

## Parameters
* **p0**:
* **otherPed**:

## Research
```json
{
 "rva": "0x04BC70B0",
 "calls": 138,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "finds otherPed's handle in the 8-slot list +0x6A4 of the ped component and resets that slot to 0x1FFFF; inverse of 0xCB3636BCC4F7AAC1, same perschar-ped call pattern | blind second reading: _BUDDY_REMOVE_PED"
}
```
