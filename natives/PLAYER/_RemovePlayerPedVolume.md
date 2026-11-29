---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REMOVE_PLAYER_PED_VOLUME

```c
// 0xBB479BFA6AEB504A
void _REMOVE_PLAYER_PED_VOLUME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8CE40",
 "calls": 397,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_REMOVE_PLAYER_PED_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume) FUN_1440edf00 removes the volume's entry from the list +0x1068 of the local player ped component that 0xEAB27527 fills; always \"if DOES_VOLUME_EXIST(v)\"; purpose of the list unknown"
}
```
