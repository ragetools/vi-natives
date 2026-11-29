---
ns: IK
aliases: ["_INVERSE_KINEMATICS_SET_DISABLED_FOR_PED"]
confidence: rage.tools exe-behaviour-medium
---
## _INVERSE_KINEMATICS_DISABLE_FOR_PED

```c
// 0x0449C28DF1540E7D
void _INVERSE_KINEMATICS_DISABLE_FOR_PED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E93330",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, ik index 0..8, bool): IK component 14531ddb0 (the same one as the _INVERSE_KINEMATICS_* handlers after it); a switch maps the index to one or two solver bits (5 -> 6 and 0x1d), set in the override mask +0x5ac with the value in +0x5b4 (14143b0f0); exactly RDR2's _INVERSE_KINEMATICS_SET_DISABLED_FOR_PED, renamed to sort before _INVERSE_KINEMATICS_IS_ACTIVE"
}
```
