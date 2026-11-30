---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _UNREGISTER_INTERACTION_ON_TRIGGERED

```c
// 0x9AFBCFD872BA77EC
void _UNREGISTER_INTERACTION_ON_TRIGGERED(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A7D0",
 "calls": 731,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_14199bf60 removes the matching delegate from the 12-byte list +0x860/+0x864/+0x868 of the class-0xD5CBB7E8 interaction, exactly the list shipped _REGISTER_INTERACTION_ON_TRIGGERED (0x19FD7C05, FUN_141834b50, cap 16) appends to; same place in the mirrored run (group < on_triggered < three more callback pairs < standalone)"
}
```
