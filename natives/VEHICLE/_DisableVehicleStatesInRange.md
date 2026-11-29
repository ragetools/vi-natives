---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_STATES_IN_RANGE

```c
// 0x3DC6DBB87789B026
void _DISABLE_VEHICLE_STATES_IN_RANGE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80A50",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_STATES_IN_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) void: component 14502b780 -> 143d6a280 walks up to 32 entries of a model list, clears bit i of the mask at +0x13c for each entry whose [+0x10,+0x14] range contains the value, then stores the value at +0x248 and sets +0x250 bit 3; one script passes 300.0; bracket as 0x5301; the name only describes the code"
}
```
