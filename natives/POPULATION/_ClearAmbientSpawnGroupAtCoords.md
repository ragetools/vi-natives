---
ns: POPULATION
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_AMBIENT_SPAWN_GROUP_AT_COORDS

```c
// 0x1C8DAE92414C774E
void _CLEAR_AMBIENT_SPAWN_GROUP_AT_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD0D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(coords): FUN_145206a40 finds the spawn group at the position, then FUN_1430f70c0(DAT_14a951d08[group], 1) resets its items, the same per-group reset as 0xF4FB"
}
```
