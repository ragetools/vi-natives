---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _ADD_CONVERSATION_CALLBACK

```c
// 0x44B99A791D87CAFE
int _ADD_CONVERSATION_CALLBACK(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF0870",
 "calls": 266,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(id, Delegate) -> int: 144c108b0 validates arg 2 as a script heap object (call sites pass new System.Delegate), finds the conversation by id in manager DAT_14ab739c0 (142aa6c00: list +0xa58, id +0x188, state +0x19c not 8/9) and registers the delegate with 1448625d0(conv+0x130, type 5, ...), returning the listener id or -1; which event type 5 is remains unknown"
}
```
