---
ns: VEHICLE
aliases: ["_CLEAR_GUID_OBJECT_TARGET"]
confidence: rage.tools estimate low
---
## _CLEAR_DRIVING_WAYPOINT_LATERAL_OFFSET

```c
// 0x07D64BA4BED55C55
void _CLEAR_DRIVING_WAYPOINT_LATERAL_OFFSET(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7FA20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_DRIVING_WAYPOINT_LATERAL_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "Zeroes +0x550 of the resolved object and the per-point floats (+0xa4, stride 0xa0) of its route at +0x478, else rebuilds points calling 14064d4c0 with 0.0, shared with _SET_DRIVING_WAYPOINT_LATERAL_OFFSET; called after 0x214452E3787C9FCD."
}
```
