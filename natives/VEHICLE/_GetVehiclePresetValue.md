---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_PRESET_VALUE

```c
// 0xB5F440FBEDEBC47E
int _GET_VEHICLE_PRESET_VALUE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A870F0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_PRESET_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> int: 143817e20 finds the id in item table DAT_14a922f18, walks its 141698260 list and returns 1432ea830 of the first entry 144e682e0 accepts, else 0; callers store it in a UI struct next to item flags; PLATE_TYPE < it < STEERING"
}
```
