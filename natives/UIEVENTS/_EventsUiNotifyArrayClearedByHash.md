---
ns: UIEVENTS
confidence: rage.tools exe-behaviour
---
## _EVENTS_UI_NOTIFY_ARRAY_CLEARED_BY_HASH

```c
// 0x94A25E5BB1EDF88E
void _EVENTS_UI_NOTIFY_ARRAY_CLEARED_BY_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CC810",
 "calls": 57,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, list*): FUN_1444d12c0 = FUN_145a74c00(UI manager FUN_140787a40, key=hash, id) exactly as _EVENTS_UI_NOTIFY_ARRAY_CLEARED does with key 0; call sites follow type_55DF1EBC096FA077.Method_23 (Clear) on the same field with source 0xE121798B; handler sits right before ARRAY_CLEARED"
}
```
