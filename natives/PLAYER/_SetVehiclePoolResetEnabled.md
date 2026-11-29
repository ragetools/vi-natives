---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_VEHICLE_POOL_RESET_ENABLED

```c
// 0x37108DFD10146EFA
void _SET_VEHICLE_POOL_RESET_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508F00",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_VEHICLE_POOL_RESET_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> FUN_14450fa50: true calls FUN_1456d8240, which (unless DAT_14a17f9d0) renumbers a table of 0x490-byte slots at 0x14a172c54; false takes another path (truncated in Ghidra); called around vehicle density changes in the airport heist; pure guess"
}
```
