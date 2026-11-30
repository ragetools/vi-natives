---
ns: ENTITY
aliases: ["_SET_PROP_CAN_BE_CARRIED"]
confidence: rage.tools estimate low
---
## _SET_PORTABLE_ENTITY_CARRY_ENABLED

```c
// 0x2A600D742A318BD9
void _SET_PORTABLE_ENTITY_CARRY_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15B90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_PORTABLE_ENTITY_CARRY_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "component id 0x2f (140adfbd0, carriable family) flags +0x10 bit 5, notifies its listener with 5 on change; set to 1 together with 4A65/CA83/0AFE on a carried prop"
}
```
