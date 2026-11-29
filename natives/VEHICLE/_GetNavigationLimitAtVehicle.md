---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_NAVIGATION_LIMIT_AT_VEHICLE

```c
// 0x46E82A5954F3ADAE
float _GET_NAVIGATION_LIMIT_AT_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84AB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_NAVIGATION_LIMIT_AT_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> float: 140b84c90 looks the vehicle position (+0x70) up with 141ffb5c0 and returns the value found, else a table value chosen on whether the driver (144eb3750) is a player; -1.0 when no vehicle; noun guessed"
}
```
