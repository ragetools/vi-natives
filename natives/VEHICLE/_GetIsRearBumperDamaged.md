---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_REAR_BUMPER_DAMAGED

```c
// 0xBC956B2BF73179A5
BOOL _GET_IS_REAR_BUMPER_DAMAGED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83900",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_REAR_BUMPER_DAMAGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: identical to 0x91C3DD274DB23C2B with model-info short +0x108 (second of the pair); same callers; part name guessed; both between GET_IS_BOAT_CAPSIZED and GET_IS_VEHICLE_ENGINE_RUNNING"
}
```
