---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_HAS_INTERACTION_BEEN_COMPLETED

```c
// 0xBBCAC00C33D6CC3C
BOOL _GET_HAS_INTERACTION_BEEN_COMPLETED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FF740",
 "calls": 491,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(interaction handle) -> bool: FUN_1409e4c30 resolves the handle as class 0xd5cbb7e8 (child objects of pool DAT_14a9b3f48, handle at +0x248) and returns bit 20 of +0x88; scripts test it after IS_PLAYER_CONTROL_ON(h) to advance a step (state 2/3) and then unblock the next interaction (0x1E2183CF); sorts before _GET_HAS_PLAYER_DISCOVERED_* and GET_LOCAL_PLAYER_AIM_STATE"
}
```
