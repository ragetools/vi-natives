---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_CAN_PED_RELOAD

```c
// 0x0C76704333786CA0
BOOL _GET_CAN_PED_RELOAD(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A822B0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_CAN_PED_RELOAD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: 144310e90(ped) -> 1406c11e0, then 1417b34a0(ped, 0, 0, 0) -> 1407f5c70; a story script retries every 100 ms (0x7F60 timer) while it is false; the model's estimate"
}
```
