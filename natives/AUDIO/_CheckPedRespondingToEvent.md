---
ns: AUDIO
confidence: rage.tools estimate low
---
## _CHECK_PED_RESPONDING_TO_EVENT

```c
// 0x63864FBF4E83982E
BOOL _CHECK_PED_RESPONDING_TO_EVENT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF2830",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_CHECK_PED_RESPONDING_TO_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int) -> bool: ped component 0x47 (FUN_144dd7540, the one GET_SCRIPT_TASK_STATUS uses) +0xAD0 == n, or last queued entry (+0xAC0, stride 0x120) +0x100 == n, or its sub-entry +0x68; one call with 183 from an event handler; reading it as the event/response type is a guess"
}
```
