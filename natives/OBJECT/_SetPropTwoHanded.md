---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_PROP_TWO_HANDED

```c
// 0x0AFE63CD19E102C4
void _SET_PROP_TWO_HANDED(Entity p0, BOOL p1);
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
 "estimate": "OBJECT::_SET_PROP_TWO_HANDED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): FUN_143c240c0 -> component 0x2f flags +0x10 bit 0, notifies its listener with 0; set and cleared together with CA83 on carried props; bit meaning guessed"
}
```
