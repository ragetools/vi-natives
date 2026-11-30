---
ns: ENTITY
aliases: ["_REMOVE_ENTITY_CUSTOM_BEHAVIOUR"]
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_EXTENSION_DATA

```c
// 0x35D23FD0882C75F8
void _REMOVE_ENTITY_EXTENSION_DATA(Entity p0);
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
 "estimate": "ENTITY::_REMOVE_ENTITY_EXTENSION_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "Clears bit 2 of +0xe4c in the ped component and destroys the object held by component 144ff0ce0 (shared with _REMOVE_ENTITY_FROM_TRACKING_TRAILS); scripts call it on peds right before _REMOVE_ENTITY_FROM_TRACKING_TRAILS."
}
```
