---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_CONVERSATION_CALLBACK

```c
// 0x8CA0A2F245D5AFB7
BOOL _REMOVE_CONVERSATION_CALLBACK(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF7CF0",
 "calls": 123,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(conversation id, handle != -1) -> bool: conversation by id, FUN_14199cd20 removes the entries of list +0x130 whose +0x14 equals the handle; the handle comes from 0x44B99A791D87CAFE(convId, delegate), which registers a script delegate on the conversation; REMOVE_C sorts before REMOVE_ENTITY_FROM_AUDIO_MIX_GROUP"
}
```
