---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_PROP_CAN_BE_CARRIED

```c
// 0x2A600D742A318BD9
void _SET_PROP_CAN_BE_CARRIED(Entity p0, BOOL p1);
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
 "estimate": "OBJECT::_SET_PROP_CAN_BE_CARRIED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): FUN_143c24650 -> component FUN_140adfbd0 (id 0x2f) flags +0x10 bit 5, notifies its listener (+0x30) with 5 on change; set to 1 with 4A65/CA83/0AFE and _SET_ENTITY_CARRYING_FLAG on a carried prop; bit meaning guessed"
}
```
