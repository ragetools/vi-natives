---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_BLACKBOARD_FLOAT_LISTENER

```c
// 0x07951F625AC95F4E
Any _CREATE_BLACKBOARD_FLOAT_LISTENER(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02BB2A60",
 "calls": 70,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Same folded code as 9278 (delegate over blackboard + method). 70 sites register it with Method_23 (float getter Method_7 +16, keys 0x2DEEFADD<<32|id, descriptor type 4 = float); callbacks compare as_f32(value), (key,value,reason) with removal flag in the high half"
}
```
