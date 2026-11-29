---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_CAR_ENTRY_ENABLED

```c
// 0x481800777FFB3580
BOOL _IS_CAR_ENTRY_ENABLED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502A70",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_CAR_ENTRY_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: FUN_145e53da0 resolves the vehicle (FUN_140d35050, CVehicle) and returns byte +0x11 of its component FUN_144eb34d0; scripts call it beside GET_ENTITY_MODEL and shape tests; the flag meaning is a guess"
}
```
