---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_GLOBAL_RACE_MODE

```c
// 0xCFC712C3B62452DB
void _SET_GLOBAL_RACE_MODE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8FAA0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_GLOBAL_RACE_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 143d52180: byte DAT_1492e155c, float DAT_1492e1514 and the 0x2C29 limit (32 when on, default 24 when off); called next to SET_ENABLE_VEHICLE_SLIPSTREAMING(true); between 0x2C29 and _SET_GLOBAL_WATER_HEIGHT_OFFSET; words guessed"
}
```
