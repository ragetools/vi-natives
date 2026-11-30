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
 "estimate_evidence": "(bool): on change stores the bool, a scale float (1.0 on / 3.0 off) and calls the 0x2C29 limit setter with 32 or default; race scripts set 1 beside SET_ENABLE_VEHICLE_SLIPSTREAMING(true) and 0 on cleanup."
}
```
