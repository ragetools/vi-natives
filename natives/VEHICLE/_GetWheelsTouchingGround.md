---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_WHEELS_TOUCHING_GROUND

```c
// 0x5B532239C068DB3A
BOOL _GET_WHEELS_TOUCHING_GROUND(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87D20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_WHEELS_TOUCHING_GROUND",
 "estimate_confidence": "low",
 "estimate_evidence": "vehicle component slot 1 (144db7a10) byte +0x224 bit 4; one caller picks impact reaction 3 when damage > 200 and this is false; noun is a guess"
}
```
