---
ns: VOLUME
confidence: rage.tools estimate low
---
## _ADD_LOCAL_PLAYER_VOLUME

```c
// 0xEAB275276BE6456D
void _ADD_LOCAL_PLAYER_VOLUME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7E220",
 "calls": 287,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VOLUME::_ADD_LOCAL_PLAYER_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume) FUN_144abe130 appends {volume,0x0101} (dedup, max 100) to the list +0x1068 of the local player ped component (DAT_14AB56E38); inverse of 0xBB479BFA; volumes come from 0x56681708 by name; purpose unknown, and the name sorts after the listing-guess rva neighbour _ADD_BOUNDS_TO_AGGREGATE_VOLUME (0x4a7e500)"
}
```
