---
ns: EVENT
confidence: rage.tools exe-behaviour-medium
---
## _EVENT_FLUSH_TRACKER_FOR_PED

```c
// 0xFF97598CE5A3A2CA
void _EVENT_FLUSH_TRACKER_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C08430",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped CPed, index) -> 143c32c10: if component 144fdf400 +0xbf0+index*8 is set, flushes it with thunk_FUN_14179ccb0, the call _EVENT_FLUSH_PED_RESPONSE_EVENT_TRACKER makes for index 3; all 8 calls pass 0; sorts after it and before _EVENT_GET_SOURCE_ENTITY_FROM_EVENT"
}
```
