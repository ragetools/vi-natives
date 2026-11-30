---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_VEHICLE_RESPONDS_TO_PLAYER

```c
// 0xDB92BB9C153F1B6B
void _SET_VEHICLE_RESPONDS_TO_PLAYER(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508FB0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_VEHICLE_RESPONDS_TO_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450fa00: resolves the vehicle, sets bit 5 of byte +0x4a9 of its component (FUN_14034b9a0) to !toggle and byte +3 of a territory-data block (+0x5f0) to !toggle. Scripts pass 0 before 0x3C83482294263CEA(vehicle,hash)."
}
```
