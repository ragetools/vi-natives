---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_ARRAY_CLEARED

```c
// 0xE8F92156D811AA3F
void _EVENTS_UI_NOTIFY_ARRAY_CLEARED(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CC860",
 "calls": 129,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(list object) -> FUN_145a74bb0: FUN_141c294f0 handle, FUN_145a74c00(UI manager, key 0, id) drops the list's cached entries (FUN_145a74cf0, mgr+3000 and +0x28) and posts message kind 3; every call site follows type_55DF1EBC096FA077.Method_23 (List.Clear) on the same field (func_0348BA, func_0583AF); twin 0x94A25E5BB1EDF88E is the by-hash form (same FUN_145a74c00 with key = hash) and sorts just befo"
}
```
