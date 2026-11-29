---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_ARRAY_REMOVED_AT_BY_HASH

```c
// 0x48F7582B86E94FA9
void _EVENTS_UI_NOTIFY_ARRAY_REMOVED_AT_BY_HASH(int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CC8B0",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(hash, list*, index): FUN_1444d1230 posts notice kind 5 with the index, keyed by hash; call sites follow Method_28(list, 0) (RemoveAt) with source 0x87BA8D29; by-hash twin of 0xB780, sorts after ARRAY_CLEARED and before FIELD_CHANGED_BY_HASH"
}
```
