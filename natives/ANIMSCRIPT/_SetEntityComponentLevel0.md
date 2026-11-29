---
ns: ANIMSCRIPT
confidence: rage.tools estimate low
---
## _SET_ENTITY_COMPONENT_LEVEL_0

```c
// 0x1E250D26787BFAE6
void _SET_ENTITY_COMPONENT_LEVEL_0(Any p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x031829E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_SET_ENTITY_COMPONENT_LEVEL_0",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity obj, float, float): raw stub jumps to 143182be0 -> 14144aed0: component 0x11 slot +0x88 (+4/+8); first of four slots (see C20A)"
}
```
