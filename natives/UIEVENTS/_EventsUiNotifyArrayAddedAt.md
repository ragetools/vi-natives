---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_ARRAY_ADDED_AT

```c
// 0x8B6E7A69382F1CE0
void _EVENTS_UI_NOTIFY_ARRAY_ADDED_AT(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CC680",
 "calls": 41,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(list*, index): FUN_145915100 resolves the script object (FUN_141c294f0) and posts a list-change notice (vtable 0x1466246c0) with kind 4 and the index when index>=0, kind 1 / index -1 when negative (kind 1 = 0xBDA2's add); family of _EVENTS_UI_NOTIFY_ARRAY_CLEARED; word ADDED_AT chosen to sort below the add pair"
}
```
