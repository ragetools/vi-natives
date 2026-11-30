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
 "estimate_evidence": "141533080: component 145162130 (the one the entity light/appearance setters use) list +0x3c/+0x40; true when any entry has bit 0 of byte +0x10d set; returns 1 when no component. shared.cs gates on it with a model check."
}
```
