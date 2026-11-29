---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FORCE_VEHICLE_DOORS_CLOSED

```c
// 0x6C3A3CC588007F74
void _FORCE_VEHICLE_DOORS_CLOSED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A81840",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_FORCE_VEHICLE_DOORS_CLOSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) void: component 14515d910 -> 143d6d980(component); one call site before a scripted sequence; the model's estimate, which fits the bracket (> _FORCE_POPULATION_, < 0x480A)"
}
```
