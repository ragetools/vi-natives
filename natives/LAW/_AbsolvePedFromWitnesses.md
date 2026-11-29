---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _ABSOLVE_PED_FROM_WITNESSES

```c
// 0x18C604751D80CE34
void _ABSOLVE_PED_FROM_WITNESSES(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C04150",
 "calls": 41,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "CPed, jurisdiction hash, bool; 142af4f50 walks every ped and calls 142af4e00(witness, ped, jurisdiction), which drops the record (the bool also walks child jurisdictions at +0x40/+0x48); jurisdiction 0 -> 142af50a0 for all; called after CLEAR_PLAYER_WANTED_LEVEL; sorts after _ABSOLVE_PED_CRIMES and before ACTIVATE_GOAL_CONTEXT"
}
```
