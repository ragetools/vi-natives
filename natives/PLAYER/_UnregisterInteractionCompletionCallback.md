---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _UNREGISTER_INTERACTION_COMPLETION_CALLBACK

```c
// 0x1398B9B9FEC0649D
void _UNREGISTER_INTERACTION_COMPLETION_CALLBACK(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A6D0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(player action, delegate) -> FUN_14450d1f0 -> FUN_1436cf5f0: class 0xD5CBB7E8 object, removes the delegate from list +0x8b0/+0x8b4/+0x8b8, the list 0x3E19E6E89A725429 (wave4 low _REGISTER_INTERACTION_COMPLETION_CALLBACK, FUN_1436cf4a0) appends to; sorts before 0xD00BBC05BA38C563 and the shipped _UNREGISTER_INTERACTION_ON_TRIGGERED"
}
```
