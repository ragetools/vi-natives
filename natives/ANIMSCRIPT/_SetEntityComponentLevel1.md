---
ns: ANIMSCRIPT
confidence: rage.tools estimate low
---
## _SET_ENTITY_COMPONENT_LEVEL_1

```c
// 0x532057B50B55360F
void _SET_ENTITY_COMPONENT_LEVEL_1(Any p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x031829A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_SET_ENTITY_COMPONENT_LEVEL_1",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity obj, float, float): raw stub jumps to 143182c40 -> 14374b290: component 0x11 slot +0x94 (+4/+8); second of four slots (see C20A)"
}
```
