---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_ARRAY_APPENDED_BY_HASH

```c
// 0x11C13DD5C42EF056
void _EVENTS_UI_NOTIFY_ARRAY_APPENDED_BY_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CC770",
 "calls": 54,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, list*): FUN_1444d13a0, same notice as 0xBDA2 (kind 1, index -1) keyed by the source hash; by-hash twin sorts just before the plain one like _EVENTS_UI_NOTIFY_FIELD_CHANGED_BY_HASH"
}
```
