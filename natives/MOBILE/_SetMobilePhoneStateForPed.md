---
ns: MOBILE
confidence: rage.tools exe-behaviour-medium
---
## _SET_MOBILE_PHONE_STATE_FOR_PED

```c
// 0xC0E4642E65478112
void _SET_MOBILE_PHONE_STATE_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16E80",
 "calls": 95,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "ped + int state -> 144c1a250: phone component (145245a70) 141c97ae0(state) for a player-style ped, else task 140d92eb0(task,state,3) given with 140d93a80; state -1 clears (144c1a2f0); same core as 0x5401; callers pass 0, 5, 7 beside IS_PED_RUNNING_MOBILE_PHONE_TASK; SET_M sorts between SET_DISABLE_TURRET_MOVEMENT and SET_NETWORK_ID_EXISTS_ON_ALL_MACHINES; matches _GET_MOBILE_PHONE_STATE_FOR_PED"
}
```
