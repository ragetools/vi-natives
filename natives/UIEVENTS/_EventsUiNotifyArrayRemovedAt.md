---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_ARRAY_REMOVED_AT

```c
// 0xB780F85471953647
void _EVENTS_UI_NOTIFY_ARRAY_REMOVED_AT(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CC900",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(list*, index): FUN_145e526e0 posts a list-change notice kind 5 (+index) for the object; plain twin of 0x48F7"
}
```
