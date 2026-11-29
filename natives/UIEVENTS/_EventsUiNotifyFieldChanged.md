---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_FIELD_CHANGED

```c
// 0x635B9DBEC306DF1D
void _EVENTS_UI_NOTIFY_FIELD_CHANGED(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CC9A0",
 "calls": 5519,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(field*) -> FUN_141517f60(UI manager, field, default key, 2) resolves the owning script object and queues a change notice; 5519 calls, each right after a store to the same field (f_8=0; notify; f_8=1; notify)"
}
```
