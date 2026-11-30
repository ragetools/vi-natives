---
ns: PED
aliases: ["_REGISTER_ENTITY_WITH_PED"]
confidence: rage.tools estimate low
---
## _RECOGNISE_ENTITY_FOR_PED

```c
// 0x5EBF4ADCC6B66A5A
void _RECOGNISE_ENTITY_FOR_PED(Ped p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3B60",
 "calls": 652,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_RECOGNISE_ENTITY_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "adds entity once to capped list (+0x194 count, +0x190 max) on ped comp 144ef6280 with a target object built by fns shared with TASK_LOOK_AT_ENTITY; scripts register many tagged peds with PLAYER_PED_ID; must sort before REFRESH_, so not REGISTER"
}
```
