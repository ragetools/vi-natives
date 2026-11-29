---
ns: VEHICLE
confidence: rage.tools estimate low
---
## CLEAR_VEHICLE_PETROLTANK_FIRE_CULPRIT

```c
// 0xD7D7C7A6864E6652
void CLEAR_VEHICLE_PETROLTANK_FIRE_CULPRIT(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7FCE0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::CLEAR_VEHICLE_PETROLTANK_FIRE_CULPRIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> component 1400f7490 -> 144119bc0 sets +0xf30 to two invalid entity handles (0x1ffff,1,0x1ffff,1): clears stored entity references; the only untaken list name between CLEAR_VEHICLE_GENERATOR_AREA_OF_INTEREST and CLEAR_VEHICLE_ROUTE_HISTORY that takes a vehicle; nothing in the code says fire"
}
```
