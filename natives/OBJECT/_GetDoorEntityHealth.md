---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_DOOR_ENTITY_HEALTH

```c
// 0x1A2EA62463046E17
float _GET_DOOR_ENTITY_HEALTH(Any* p0);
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
 "estimate_evidence": "143ce2a70: door -> entity (+0x2c, 140e17100) -> object component, returns half-float at (+0x40)+0xe0, -1.0 when none. gunnut tests X(_GET_DOOR_FROM_HASH(..)) < 5.0; criminalfail picks the door with the larger value."
}
```
