---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_PILOT_ASSIST

```c
// 0xA27BA470752F9564
void _DISABLE_VEHICLE_PILOT_ASSIST(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80990",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_PILOT_ASSIST",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets bit 7 of +0x10 of the per-vehicle flight/AI settings component 145299740 (shared with SET_VEHICLE_DISABLE_HEIGHT_MAP_AVOIDANCE) and fires change event 7; airport heist drone script sets it when its drone camera starts."
}
```
