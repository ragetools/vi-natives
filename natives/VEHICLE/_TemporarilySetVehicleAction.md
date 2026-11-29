---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TEMPORARILY_SET_VEHICLE_ACTION

```c
// 0xCFA56EAFB3B46504
void _TEMPORARILY_SET_VEHICLE_ACTION(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CB2A0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_TEMPORARILY_SET_VEHICLE_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, durationMs, bool) -> 1444d4490: unless the vehicle intelligence already runs task 0x239 (1450c9980), allocates task 0x239 (+0xd0) with params {0x26, duration, 7}, bool at +0x2dd, gives it via 140379840; scripts pass 2000/3000 ms on a tag vehicle; sorts after the telemetry run and before TEXT_BLOCK_DELETE; what action 0x26 does is open"
}
```
