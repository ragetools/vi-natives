---
ns: ENTITY
confidence: rage.tools estimate low
---
## _UPDATE_VISUAL_STATE_ON_ENTITY

```c
// 0xC98DB4FF5D1D01DF
void _UPDATE_VISUAL_STATE_ON_ENTITY(Entity p0, Any p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C18410",
 "calls": 106,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_UPDATE_VISUAL_STATE_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity handle key into a swiss table under the entity render lock; 64-bit state hashes passed per variant, followed by _SET_ENTITY_LIGHTS_ENABLED; also used on a cellphone object."
}
```
