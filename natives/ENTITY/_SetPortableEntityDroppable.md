---
ns: ENTITY
aliases: ["_SET_PROP_IS_HEAVY"]
confidence: rage.tools estimate low
---
## _SET_PORTABLE_ENTITY_DROPPABLE

```c
// 0xCA831A2D6C5430B0
void _SET_PORTABLE_ENTITY_DROPPABLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15C70",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_PORTABLE_ENTITY_DROPPABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "component 0x2f flags +0x10 bit 2 (adds the component when missing), notifies its listener with 2; set on carried props with 2A60/0AFE, cleared with _SET_ENTITY_CARRYING_FLAG; bit meaning guessed"
}
```
