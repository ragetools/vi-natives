---
ns: PED
aliases: ["_READY_PED_FOR_PLAYER"]
confidence: rage.tools estimate low
---
## _QUEUE_PED_PLAYER_PROXIMITY_REFRESH

```c
// 0xD8D8F1CE7E5BC02B
void _QUEUE_PED_PLAYER_PROXIMITY_REFRESH(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04504830",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_QUEUE_PED_PLAYER_PROXIMITY_REFRESH",
 "estimate_confidence": "low",
 "estimate_evidence": "If the local player and the ped are within 200 m runs FUN_14284eb40 on both, then sets a component state +0x5d0 of the player or ped to 0x23; one call right after creating a persistent character's ped."
}
```
