---
ns: ENTITY
aliases: ["_GET_IS_PED_CARRY_TASK_ACTIVE"]
confidence: rage.tools estimate low
---
## _GET_IS_CARRYING_SOMETHING

```c
// 0xC422CF44DBFC497F
BOOL _GET_IS_CARRYING_SOMETHING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B1F0",
 "calls": 199,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_CARRYING_SOMETHING",
 "estimate_confidence": "low",
 "estimate_evidence": "Dynamic entity -> same carry component, returns (flags +0x130 & 0xA) != 0. Scripts call it on tagged peds and then detach props not attached to that ped; sorts after 0xDBA0 (_GET_IS_CARRYING_ENTITY). Exact noun unsettled."
}
```
