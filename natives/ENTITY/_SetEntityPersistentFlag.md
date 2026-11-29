---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_PERSISTENT_FLAG

```c
// 0x6CAF7C79B4758F44
void _SET_ENTITY_PERSISTENT_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16AE0",
 "calls": 43,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_PERSISTENT_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: entity -> component through DAT_14ab56e30 (141ac5270 get-or-create, 140a0aa60 lookup): +0x180 bit 2 set or cleared by the bool, notifies via +0x1a0 when set; callers always follow it with 0x765B9BD2CFF1E0E3 on the same entity and SET_TRANSPORT_CONFIG_FLAG; same bracket as 0x2324, after it"
}
```
