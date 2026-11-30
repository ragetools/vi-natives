---
ns: ENTITY
aliases: ["_SET_EFFECT_GROUP_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_DYNAMIC_ENTITY_UPDATES_ENABLED

```c
// 0x2F6158CF3B9BB53C
int _SET_DYNAMIC_ENTITY_UPDATES_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD7050",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ENTITY::_SET_DYNAMIC_ENTITY_UPDATES_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "writes the enabled byte +8 of every child of global system 0x1492e0490 (+0x20 list, +0x48, +0x60), the system 0xCE91 flags door objects in; returns constant 1; scripts pass 0 before a scripted scene and 1 after. System identity guessed."
}
```
