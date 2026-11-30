---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _UNREGISTER_INTERACTION_ON_USE_END

```c
// 0x49C4F0018C4927CC
void _UNREGISTER_INTERACTION_ON_USE_END(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A8F0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(player action, delegate) -> FUN_14450d180 -> FUN_1436cf3c0: removes the delegate from list +0x838/+0x83c/+0x840, the list 0x5223E33416987939 appends to (FUN_1436cf270 via FUN_144513cf0); unregister order ON_TRIGGERED (+0x860) < 9CC6 (+0x810) < 85D4 (+0x888) < 49C4 (+0x838) < STANDALONE matches register order 19FD < 9F9B < 738C < 5223 < STANDALONE; wave3 reads 5223 as ON_USE_END (it re-enables the"
}
```
