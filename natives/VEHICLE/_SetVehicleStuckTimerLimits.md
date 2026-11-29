---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_STUCK_TIMER_LIMITS

```c
// 0xBF127666B81CD656
void _SET_VEHICLE_STUCK_TIMER_LIMITS(Entity p0, int p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A94A20",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_STUCK_TIMER_LIMITS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int, int, int, int) -> 144a9c140: component 1400f7490 -> 144119f10 stores the four values as u16 at +0x20/+0x22/+0x24/+0x26; scripts pass (3000,3000,3000,3000) right before ADD_VEHICLE_STUCK_CHECK_WITH_WARP and (8000,8000,8000,20000), like GTA V's four stuck kinds (roof, side, hung up, jammed); IS_VEHICLE_STUCK_TIMER_UP reads another component, so the link is a guess; aft"
}
```
