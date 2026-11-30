---
ns: PED
aliases: ["_GET_PED_IS_PERFORMING_ACTION"]
confidence: rage.tools estimate low
---
## _GET_PED_IS_INTERACTING_WITH_ENTITY

```c
// 0xCA018921C3D2107A
BOOL _GET_PED_IS_INTERACTING_WITH_ENTITY(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCCFC0",
 "calls": 18,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_IS_INTERACTING_WITH_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Checks two task/move subobjects at +0x1dc0 of the ped's motion component (type ids 0x62c05182 with state 3..4, or 0x918dbd5a with a live entity at +0x2c); scripts OR it with GET_PED_IS_DOING_COMBAT_ROLL. Action unread."
}
```
