---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_INTERACTION_ENTITY_VARIANT

```c
// 0xE7F6642277E42D09
void _SET_INTERACTION_ENTITY_VARIANT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3390",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_INTERACTION_ENTITY_VARIANT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, int) -> FUN_1444ee3b0: entity component 0x22 (FUN_140a0aa60, added through FUN_140651480 id 0x22 when missing), FUN_1440ce530(component, value); scripts pass 0 after 0x588B18CE creates the components on an item entity; sibling of 0x95D7 (_SET_INTERACTION_VARIANT estimate, same component); must sort before 0x4472"
}
```
