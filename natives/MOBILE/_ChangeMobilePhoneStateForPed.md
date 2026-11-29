---
ns: MOBILE
confidence: rage.tools estimate low
---
## _CHANGE_MOBILE_PHONE_STATE_FOR_PED

```c
// 0x540105F37D54FE21
void _CHANGE_MOBILE_PHONE_STATE_FOR_PED(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C128E0",
 "calls": 75,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MOBILE::_CHANGE_MOBILE_PHONE_STATE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped + pointer to a struct {state, float, byte, ..., entity at +0x1c, int at +0x30}: checks 1418d5a50(ped,state,b), writes the phone component (145245a70) state via 141c97ae0 and +0x80/+0x81, else builds task 140d92eb0(task,state,3) and gives it (140d93a80); callers use states 0, 2, 5, 16 beside IS_PED_RUNNING_MOBILE_PHONE_TASK; must sort before _CREATE_MOBILE_PHONE_FOR_PED, so not "
}
```
