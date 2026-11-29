---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_BLACKBOARD_BOOL_LISTENER

```c
// 0x9278B505EEAE400F
Any _CREATE_BLACKBOARD_BOOL_LISTENER(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02BB29C0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Handler = thunk 0x14081b9b0(arg0=blackboard, arg1=bound method): allocates a 0x50 GC object (vtable 0x14633d530) binding the method to blackboard+0x10->+0xa8 and returns it; machine code is identical to 0795/43B7/0644/A64E (linker-folded template). Type from call sites only: result passed to blackboard Method_17 (bool getter Method_1 +16); every callback casts the value cell to byte"
}
```
