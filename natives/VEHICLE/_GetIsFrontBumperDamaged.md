---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_FRONT_BUMPER_DAMAGED

```c
// 0x91C3DD274DB23C2B
BOOL _GET_IS_FRONT_BUMPER_DAMAGED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A838A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_FRONT_BUMPER_DAMAGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> damage component 144db7b80, parts of type 0x6897F5C3 (14038a930) matched to model-info short +0x106, true when the part ratio +0x10/max is > 0; scripts OR it with 0xBC956B2BF73179A5 and IS_VEHICLE_DOOR_DAMAGED doors 4,5,0,2; the part (bumper) is a guess"
}
```
