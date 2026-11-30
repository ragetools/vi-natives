---
ns: PED
confidence: rage.tools estimate low
---
## _GET_SCHEDULE_ACTIVITY_OF_PED

```c
// 0xCBF4A825090C5505
int _GET_SCHEDULE_ACTIVITY_OF_PED(Ped p0);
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
 "estimate_evidence": "ped -> FUN_1424dac70: task slot 0x78 in +0x650 or perschar record (+0x48 via the perschar lookup) -> returns **(+0x10) id; one script ORs it with PED_HAS_USE_SCENARIO_TASK and _GET_SCRIPTED_DYNAMIC_BEHAVIOUR_OF_PED as a busy test; noun guessed"
}
```
