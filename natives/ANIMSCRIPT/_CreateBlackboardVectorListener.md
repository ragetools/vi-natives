---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_BLACKBOARD_VECTOR_LISTENER

```c
// 0xA64EB6AE4C2C9799
Any _CREATE_BLACKBOARD_VECTOR_LISTENER(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02BB2C40",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(blackboard, delegate) -> listener: callee 14081b9a0 shared with the BOOL/FLOAT listeners; result registered with Method_28 whose getter Method_12 fills 16-byte slots (f_78, f_88, f_B8, f_C8); last of the typed listener run, before CE97 and _GET_ANIM_SCRIPT_DATA"
}
```
