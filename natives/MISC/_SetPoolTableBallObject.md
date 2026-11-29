---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_POOL_TABLE_BALL_OBJECT

```c
// 0x031736BF9126F80D
void _SET_POOL_TABLE_BALL_OBJECT(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E911D0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(object, ball index, pool table id) -> void: resolves a CObject (14133bbd0) and the table; 1438fea40 sets the reference at +0x600 + index*0x10, marks the ball record +0x760 + index*0x80 and copies the object's transform into it"
}
```
