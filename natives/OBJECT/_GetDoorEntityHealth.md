---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_DOOR_ENTITY_HEALTH

```c
// 0x1A2EA62463046E17
float _GET_DOOR_ENTITY_HEALTH(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1A40",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_DOOR_ENTITY_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id) -> float: FUN_140e17100 door -> entity (+0x2c) -> object component 5 (FUN_144fbbe70), half-float at (+0x40)->+0xe0, -1 when none; gunnut tests it < 5.0, criminalfail compares two doors; quantity a guess"
}
```
