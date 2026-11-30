---
ns: VEHICLE
aliases: ["_SET_VEHICLE_STAGE_DURATION"]
confidence: rage.tools estimate low
---
## _REGISTER_VEHICLE_STUCK_TIMEOUT

```c
// 0x1AD3930C68CFA872
void _REGISTER_VEHICLE_STUCK_TIMEOUT(Vehicle p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8CB50",
 "calls": 170,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_REGISTER_VEHICLE_STUCK_TIMEOUT",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component 144db7a10 (shared with BRING_VEHICLE_TO_HALT) int +0x230+index*4 = value; scripts set indices 0..3 to 5000 or 10000 ms; 170 calls; name forced by window between REFILL and RELEASE."
}
```
