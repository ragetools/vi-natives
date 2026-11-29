---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_PROTAGONIST_RELATIONSHIP_LEVEL_LOWER_BOUND

```c
// 0x2A5FB5EBF1CD7145
void _SET_PROTAGONIST_RELATIONSHIP_LEVEL_LOWER_BOUND(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045088B0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(int) -> FUN_145f18420: player manager DAT_14a94b7a8 +0x18c = value; thunk_FUN_142851bd0 (0xE511D254B392363D, _SET_PROTAGONIST_RELATIONSHIP_LEVEL) clamps the level +0x17c to at least +0x18c and at most +0x188 and 100; the story script feeds it _GET_RELATIONSHIP_STAT_INT(0x403BB5C0) unless flag 0xB3156907, else calls 0x415CCE4D7FD22084 (0 args, the reset); LOWER/UPPER keep 2A5F < B73A < E511 (MIN/M"
}
```
