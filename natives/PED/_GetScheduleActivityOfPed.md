---
ns: PED
confidence: rage.tools estimate low
---
## _GET_SCHEDULE_ACTIVITY_OF_PED

```c
// 0xCBF4A825090C5505
int _GET_SCHEDULE_ACTIVITY_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE650",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_SCHEDULE_ACTIVITY_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_1424dac70: +0x650 task slot 0x78, entity +0x118 in pool 0x149e24cc0, returns **(+0x10); script ORs it with PED_HAS_USE_SCENARIO_TASK and _GET_SCRIPTED_DYNAMIC_BEHAVIOUR_OF_PED; noun guessed from the bracket before _GET_SCHEDULE_CURRENT_ENTRY_OF_PERSCHAR"
}
```
