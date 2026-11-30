---
ns: ENTITY
aliases: ["_SET_PROP_TWO_HANDED"]
confidence: rage.tools estimate low
---
## _SET_PORTABLE_ENTITY_STEALABLE

```c
// 0x0AFE63CD19E102C4
void _SET_PORTABLE_ENTITY_STEALABLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15CD0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_PORTABLE_ENTITY_STEALABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "component 0x2f flags +0x10 bit 0, notifies its listener with 0; set and cleared together with CA83 on carried props (cubanintro, 0xD72B258A); bit meaning guessed"
}
```
