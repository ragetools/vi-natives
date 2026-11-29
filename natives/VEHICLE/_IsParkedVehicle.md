---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_PARKED_VEHICLE

```c
// 0x6A3A984C13B3B0E7
BOOL _IS_PARKED_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89130",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_PARKED_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> CVehicle, core component 0x12 (1450572a0) byte +0xac; a vehicle-event sampler raises event 44 when it holds and the vehicle is within 30 m of another; meaning of +0xac unread, word a guess; must sort after 0x6926 and before 0xEADD"
}
```
