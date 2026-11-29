---
ns: MOBILE
confidence: rage.tools exe-behaviour-medium
---
## _CAN_PED_ENTER_MOBILE_PHONE_STATE

```c
// 0x6F1311684178A291
BOOL _CAN_PED_ENTER_MOBILE_PHONE_STATE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04C12590",
 "calls": 26,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "ped (CPed 0x94821659) + state + bool -> 1418d5a50(ped,state,b), the same check 0x5401 (FUN_144c221a0) runs before applying a phone state; callers pass (PLAYER_PED_ID(), -1, 0) after _GET_MOBILE_PHONE_STATE_FOR_PED()==-1 and beside IS_PED_RUNNING_MOBILE_PHONE_TASK; sorts in the run that reaches _CREATE_MOBILE_PHONE_FOR_PED"
}
```
