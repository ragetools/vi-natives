---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_OBJECT_CHANGED

```c
// 0x507C851CDE6B95C6
void _EVENTS_UI_NOTIFY_OBJECT_CHANGED(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CCAB0",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(object*): FUN_1444d1190 -> FUN_14230c740(UI manager FUN_140787a40, object, default key): marks the script object dirty and queues a whole-object notice (type 2) on manager +0x1a48; call sites follow writes to several fields of one object; sorts after _EVENTS_UI_NOTIFY_FIELD_CHANGED and before PEEK_MESSAGE"
}
```
