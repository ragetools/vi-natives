---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_WORLD_LOCATION_SWAP

```c
// 0x643DD00429F52E8E
void _CLEAR_WORLD_LOCATION_SWAP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE620",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_WORLD_LOCATION_SWAP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash): 143cea4e0 erases the hash from map DAT_149e25450/58 (0x90 groups, count --DAT_149e25454); 0xEDE6 (143cdc6b0, SET_V..SHAKE_CAM range) inserts a -> b into the same map; scripts call it right after 0x4800(loc, 0); noun chosen so both the clear and the set sort; SWAP is a guess"
}
```
