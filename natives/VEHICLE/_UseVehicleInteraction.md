---
ns: VEHICLE
aliases: ["_TRIGGER_VEHICLE_ACTION"]
confidence: rage.tools estimate low
---
## _USE_VEHICLE_INTERACTION

```c
// 0x128FB78EEF05D67F
void _USE_VEHICLE_INTERACTION(Vehicle p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03826BA0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_USE_VEHICLE_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "143826c00 -> same +0x10a0 +0x2b40 manager -> 1438197d0 with an action hash and two ints. gamemodes calls it for every action except 0x60FFB827, which it handles by toggling SET_VEHICLE_ENGINE_ON instead."
}
```
