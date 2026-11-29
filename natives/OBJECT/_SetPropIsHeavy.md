---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_PROP_IS_HEAVY

```c
// 0xCA831A2D6C5430B0
void _SET_PROP_IS_HEAVY(Entity p0, BOOL p1);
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
 "estimate": "OBJECT::_SET_PROP_IS_HEAVY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): FUN_143c241b0 -> component 0x2f flags +0x10 bit 2 (adds the component when missing), notifies its listener with 2; cleared with 0AFE and _SET_ENTITY_CARRYING_FLAG(..,16,0); bit meaning guessed"
}
```
