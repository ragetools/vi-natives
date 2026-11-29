---
ns: PED
confidence: rage.tools estimate medium
---
## _SET_PED_COMBAT_ATTRIBUTE_HASH

```c
// 0xBE1B8DA3428AAFFE
void _SET_PED_COMBAT_ATTRIBUTE_HASH(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7BC0",
 "calls": 110,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_COMBAT_ATTRIBUTE_HASH",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_PED_ACCURACY_PROFILE < SET_PED_COMBAT_ABILITY < SET_PED_COMBAT_ATTRIBUTES < SET_PED_COMBAT_BEHAVIOUR < SET_PED_COMBAT_ATTRIBUTE_HASH < SET_PED_COMBAT_INFO < SET_PED_COMBAT_MOVEMENT < SET_PED_COMBAT_RANGE < SET_PED_COMBAT_STYLE_MOD; "
}
```
