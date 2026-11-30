---
ns: VEHICLE
aliases: ["_SET_VEHICLE_CAN_DETACH_PARTS"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_PART_CAN_BE_BROKEN_OFF

```c
// 0x4206462198644846
void _SET_VEHICLE_PART_CAN_BE_BROKEN_OFF(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x02B79260",
 "calls": 39,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_PART_CAN_BE_BROKEN_OFF",
 "estimate_confidence": "low",
 "estimate_evidence": "damage component 0x15 byte +0x2b0 bit 1 = !toggle; always called together with 0x5F3B (bit 0) and 0x763A (bit 2) to set up part damage; bit meaning is a guess"
}
```
