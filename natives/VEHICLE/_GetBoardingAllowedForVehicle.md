---
ns: VEHICLE
aliases: ["_GET_CAN_VEHICLE_ENGINE_START"]
confidence: rage.tools estimate low
---
## _GET_BOARDING_ALLOWED_FOR_VEHICLE

```c
// 0x0CB72C05680C2188
BOOL _GET_BOARDING_ALLOWED_FOR_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82310",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_BOARDING_ALLOWED_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle with a given component; when component flag bit 4 is set and the velocity squared is under 100 (speed < 10), returns float +0x68 > 0. gamemodes gates two vehicle cases on it. Noun guessed."
}
```
