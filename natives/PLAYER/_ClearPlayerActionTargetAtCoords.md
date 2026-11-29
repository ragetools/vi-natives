---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_PLAYER_ACTION_TARGET_AT_COORDS

```c
// 0x9DBF793AA7A8D112
void _CLEAR_PLAYER_ACTION_TARGET_AT_COORDS(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FD4F0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(hash, vec3) -> FUN_1436d8ae0 walks library list +0x7C00 (count +0x7BFC), FUN_1436d1050 matches type == hash and the position, calls the entry vfunc +0x10 and erases it; coordinate twin of 0xA3F8F2105652CAD0 (hash, entity) right after it; scripts call it with 0x5D040C4D on the coords they passed to 0x6176263D9ADFEB38(0x5D040C4D, coords, 0)"
}
```
