---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _SET_VEHICLE_STUCK_TIMER_LIMITS

```c
// 0xBF127666B81CD656
void _SET_VEHICLE_STUCK_TIMER_LIMITS(Vehicle p0, int onRoofMs, int onSideMs, int hungUpMs, int jammedMs);
```

## Parameters
* **p0**:
* **onRoofMs**:
* **onSideMs**:
* **hungUpMs**:
* **jammedMs**:

## Research
```json
{
 "rva": "0x04A94A20",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "Vehicle component (shared with EXPLODE_VEHICLE etc.) stores four values as u16 at +0x20..+0x26; scripts pass (3000,3000,3000,3000) right before ADD_VEHICLE_STUCK_CHECK_WITH_WARP and (8000,8000,8000,20000): the four stuck-timer kinds.",
 "estimate": "VEHICLE::_SET_VEHICLE_STUCK_TIMER_LIMITS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int, int, int, int) -> 144a9c140: component 1400f7490 -> 144119f10 stores the four values as u16 at +0x20/+0x22/+0x24/+0x26; scripts pass (3000,3000,3000,3000) right before ADD_VEHICLE_STUCK_CHECK_WITH_WARP and (8000,8000,8000,20000), like GTA V's four stuck kinds (roof, side, hung up, jammed); IS_VEHICLE_STUCK_TIMER_UP reads another component, so the link is a guess; aft"
}
```
