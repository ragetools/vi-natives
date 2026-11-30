---
ns: PED
aliases: ["_SET_ESCALATION_LEVEL_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_ENEMY_ALERT_LEVEL

```c
// 0x42048AA32DF5BD8A
void _SET_ENEMY_ALERT_LEVEL(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6BF0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ENEMY_ALERT_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes int +0x16C of the ped's targeting/perception component (slot 0x40); scripts pass 1 or 3 together with the perception-profile native 0x6B61; sibling 0x9BA0 writes +0x170."
}
```
