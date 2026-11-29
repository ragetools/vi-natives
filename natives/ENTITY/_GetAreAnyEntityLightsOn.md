---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ARE_ANY_ENTITY_LIGHTS_ON

```c
// 0x80A59E1951907606
BOOL _GET_ARE_ANY_ENTITY_LIGHTS_ON(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C08C20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_ARE_ANY_ENTITY_LIGHTS_ON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> bool: 141533080: component 145162130 (the one wave-3 _SET_ENTITY_AUXILIARY_LIGHTS_ENABLED and _SET_ENTITY_APPEARANCE_STATE use) list +0x3c/+0x40, true when an entry has bit 0 of byte +0x10d (true also when the entity or component is missing); what the bit means is a guess"
}
```
