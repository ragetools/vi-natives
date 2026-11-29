---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_CUSTOM_BEHAVIOUR

```c
// 0x35D23FD0882C75F8
void _REMOVE_ENTITY_CUSTOM_BEHAVIOUR(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10E90",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_REMOVE_ENTITY_CUSTOM_BEHAVIOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 143c29bf0: clears bit 2 of +0xe4c in component 144fa1860 (the ped component 0x60000) and releases the object of component 144ff0ce0 (1440afd90 calls its destructor); scripts call it on _TAG_GET_PED peds; meaning guessed"
}
```
