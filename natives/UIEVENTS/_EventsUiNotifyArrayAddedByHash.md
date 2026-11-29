---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_ARRAY_ADDED_BY_HASH

```c
// 0x320756966C76D04C
void _EVENTS_UI_NOTIFY_ARRAY_ADDED_BY_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CC6D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, scriptObject) -> 1444d14c0: script object -> handle (141c294f0), builds the array-change event (vtable 0x1466246c0, kind 1) like its neighbours; with 0x3E9C (1 cell) it is the X_BY_HASH/X pair between _NOTIFY_ARRAY_ADDED_AT and _NOTIFY_ARRAY_APPENDED_BY_HASH; one site loops it once per new element"
}
```
