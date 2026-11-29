---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _PROTECT_ENTITY_FLAG_B

```c
// 0x23A7A4429A41EACE
void _PROTECT_ENTITY_FLAG_B(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C710",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_PROTECT_ENTITY_FLAG_B",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: the same code as 0x211100CAE409CC8F (144aa5820 -> 141b2c4a0 flag 0x3e), next handler; two entry points for one flag, the names only keep the order"
}
```
