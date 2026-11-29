---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_ARRAY_APPENDED

```c
// 0xBDA2D65CB47B15BE
void _EVENTS_UI_NOTIFY_ARRAY_APPENDED(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CC7C0",
 "calls": 97,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(list*): FUN_1444d1310 posts a list-change notice kind 1 index -1 (RCX=0xFFFFFFFF00000001) for the object; called after List.Add; sorts before _EVENTS_UI_NOTIFY_ARRAY_CLEARED_BY_HASH"
}
```
