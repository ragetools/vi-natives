---
ns: OBJECT
aliases: ["_SET_OBJECT_CAN_TAKE_DAMAGE"]
confidence: rage.tools estimate low
---
## _SET_OBJECT_ENABLE_DAMAGE

```c
// 0x263424AFBCBFBE12
void _SET_OBJECT_ENABLE_DAMAGE(Object p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17130",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_ENABLE_DAMAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "Object component 144e8f970 byte +0xb8 bit0 = toggle; every caller sets 1 on a tagged prop and follows with SET_ENTITY_MAX_HEALTH(100) and SET_ENTITY_PROOFS, suggesting it makes the prop damageable; meaning of the bit unconfirmed"
}
```
