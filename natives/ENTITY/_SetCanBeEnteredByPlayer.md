---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_CAN_BE_ENTERED_BY_PLAYER

```c
// 0x5A45C32091206DB5
void _SET_CAN_BE_ENTERED_BY_PLAYER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12990",
 "calls": 107,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_CAN_BE_ENTERED_BY_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: byte +0x1D9 of the archetype slot 0x426 component; bracket SET_CAN_AUTO_VAULT_ON_ENTITY..SET_CAN_CLIMB_ON_ENTITY only; reader of the byte not found"
}
```
