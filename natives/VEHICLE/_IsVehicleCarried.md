---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_CARRIED

```c
// 0x3C78FFBE0EB10A9B
BOOL _IS_VEHICLE_CARRIED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89EC0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_CARRIED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> attachment component 144dc3fe0 (the one 0x1595 reads parent +0x40 from) byte +0xa0; scripts skip a vehicle when IS_VEHICLE_ATTACHED_TO_TRAILER, IS_ENTITY_IN_WATER, this or 0x1595 hold; meaning of +0xa0 guessed; bracket _IS_VEHICLE_BROUGHT_TO_HALT.._IS_VEHICLE_DOOR_BROKEN"
}
```
