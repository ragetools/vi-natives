---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_POOL_BALL_POSITION

```c
// 0x70B8F3167CBC667E
void _SET_POOL_BALL_POSITION(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E910C0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(pool table id, ball index, vec2) -> void: 1438ff550(table, index, xy) maps the 2D table-space point through the table transform (+0xbd020..+0xbd058) and places that ball (1438ff450 checks it); the pool script calls it with a ball index and a packed 2D point"
}
```
