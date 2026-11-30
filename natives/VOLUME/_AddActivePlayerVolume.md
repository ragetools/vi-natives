---
ns: VOLUME
aliases: ["_ADD_LOCAL_PLAYER_VOLUME"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_ACTIVE_PLAYER_VOLUME

```c
// 0xEAB275276BE6456D
void _ADD_ACTIVE_PLAYER_VOLUME(int volume);
```

## Parameters
* **volume**:

## Research
```json
{
 "rva": "0x04A7E220",
 "calls": 287,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(volume) 144abe130 appends {volume,0x0101} (dedup, max 100) to list +0x1068 of the local player ped component; volumes come from _TAG_GET_VOLUME; reaches volume helpers shared with _CREATE_ANTI_GRIEF_VOLUME; 287 calls | third blind reading agrees: _ADD_ACTIVE_VOLUME_FOR_PLAYER"
}
```
