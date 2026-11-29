---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SUPPRESS_AMBIENT_VEHICLES_THIS_FRAME

```c
// 0xAA022C2DAAC91D0E
void _SUPPRESS_AMBIENT_VEHICLES_THIS_FRAME();
```

## Research
```json
{
 "rva": "0x044FD090",
 "calls": 65,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "VEHICLE::_SUPPRESS_AMBIENT_VEHICLES_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args: FUN_141dc89c0(0x1FFFF no-entity, flag 1<<56) appends a 12-byte request to the per-frame list 0x147F4B640; called every frame beside SET_RANDOM_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME / DISABLE_AMBIENT_ROAD_POPULATION; name from use, not from the consumer"
}
```
