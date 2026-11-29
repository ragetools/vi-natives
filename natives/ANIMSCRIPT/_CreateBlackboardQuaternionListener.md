---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_BLACKBOARD_QUATERNION_LISTENER

```c
// 0x43B7B995FD682F72
Any _CREATE_BLACKBOARD_QUATERNION_LISTENER(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02BB2B00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(blackboard, delegate) -> listener: same callee 14081b9a0 as _CREATE_BLACKBOARD_BOOL/FLOAT_LISTENER; result registered with blackboard Method_32 whose getter Method_16 fills 16-byte slots; order BOOL < FLOAT < 43B7 < 0644 < A64E: a 16-byte type before 0644 (8-byte slot, likely STRING) and VECTOR"
}
```
