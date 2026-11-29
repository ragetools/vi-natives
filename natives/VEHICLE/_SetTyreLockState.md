---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_TYRE_LOCK_STATE

```c
// 0x26C8AB6462ED073B
void _SET_TYRE_LOCK_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91850",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_TYRE_LOCK_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int -1..3) -> 144a9f860: wheels component 14515d910; for archetype hashes 0x88a1133a093aad / 0xfefb66e4c27a507ed it maps the index through 1466cea10, for 0xfda9bea1d416f987 through 1466cea20, then 143d6d9b0(wheels, value), -1 passes 0; callers set 3 then 0 beside SET_VEHICLE_DOORS_LOCKED / handbrake on parked vehicles; \"lock\" guessed; sorts before 0x7467 and SET_VEHICLE_A"
}
```
