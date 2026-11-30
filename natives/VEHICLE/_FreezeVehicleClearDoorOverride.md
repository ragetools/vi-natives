---
ns: VEHICLE
aliases: ["_FREEZE_VEHICLE_AUDIO_CLEAR_COUNTER"]
confidence: rage.tools estimate low
---
## _FREEZE_VEHICLE_CLEAR_DOOR_OVERRIDE

```c
// 0x29BCE81127E769D6
void _FREEZE_VEHICLE_CLEAR_DOOR_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF2C00",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_FREEZE_VEHICLE_CLEAR_DOOR_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component record at +0xF38: zeroes the field at +8 and frees the record when all four fields are zero; called right after unlocking a door with SET_VEHICLE_INDIVIDUAL_DOORS_LOCKED."
}
```
