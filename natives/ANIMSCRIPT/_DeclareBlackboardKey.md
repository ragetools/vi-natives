---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _DECLARE_BLACKBOARD_KEY

```c
// 0xCE97EBA619D25DA6
void _DECLARE_BLACKBOARD_KEY(int p0, int p1, int p2, int p3, int p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x02BB2CE0",
 "calls": 9,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "(scope 7, key hash, value type 0/5/8, owner hash, 1/2, bool): 145b58a30 appends {hash, scope, type, flag, 2-bool} to the global table DAT_147bdd828 (count DAT_147bdd824) and indexes it (141d72d90); scripts call it in static initialisers beside 0xE6770DEA00000000|key; sorts after the listeners, before _GET_ANIM_SCRIPT_DATA"
}
```
