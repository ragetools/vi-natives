---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OBJECT_TARGETTABLE_OPTION_8

```c
// 0x2B4E089BA69A7F64
void _SET_OBJECT_TARGETTABLE_OPTION_8(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17630",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_TARGETTABLE_OPTION_8",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, bool) -> 144118980 -> 1412b3c60(entity, bool, 0x16): targeting component 0x3B flag 0x16, the flag _SET_ENTITY_TARGETTABLE maps from mask bit 8 (256); one script sets 1 on a list of props and 0 on cleanup; sorts after 0x5998 and before SET_OBJECT_TARGETTABLE; the word is unknown"
}
```
