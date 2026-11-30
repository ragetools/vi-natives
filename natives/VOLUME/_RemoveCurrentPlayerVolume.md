---
ns: VOLUME
aliases: ["_REMOVE_PLAYER_PED_VOLUME"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _REMOVE_CURRENT_PLAYER_VOLUME

```c
// 0xBB479BFA6AEB504A
void _REMOVE_CURRENT_PLAYER_VOLUME(Volume volume);
```

## Parameters
* **volume**:

## Research
```json
{
 "rva": "0x04A8CE40",
 "calls": 397,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Removes the 0x18 entry with this id from list +0x1068 of the local player ped component (DAT_14ab56e38), the list 0xEAB2 fills, and releases its handle (140a41210). 397 call sites pass _TAG_GET_VOLUME. CURRENT, a synonym of local, is chosen for the sort. | adjudicated (A)"
}
```
