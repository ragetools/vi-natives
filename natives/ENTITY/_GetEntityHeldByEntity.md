---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ENTITY_HELD_BY_ENTITY

```c
// 0x516CCA3A3FB37DC3
Entity _GET_ENTITY_HELD_BY_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83230",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "ENTITY::_GET_ENTITY_HELD_BY_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> entity: 144ab2530 resolves the handle, component 144eaa5a0, entry 0xF8C4FCF4 in its list (+0x754/+0x758, 145050850), returns the entity handle at +0x48; scripts test DOES_ENTITY_EXIST on it; bracket GET_ENTITY_ATTACHED_TO_TOW_TRUCK..0xD682BA28A7788719"
}
```
