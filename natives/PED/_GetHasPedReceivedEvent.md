---
ns: PED
confidence: rage.tools exe-behaviour
---
## _GET_HAS_PED_RECEIVED_EVENT

```c
// 0x516A49E480F6F6A7
BOOL _GET_HAS_PED_RECEIVED_EVENT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCB090",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, event type < 0x124): FUN_1450e52e0(intel+0x10,type) != 0, the same last-received-time array _GET_HAS_PED_RECEIVED_EVENT_RECENTLY (FUN_142145aa0) tests against a time window; the bare name sorts right after the _RECENTLY one"
}
```
