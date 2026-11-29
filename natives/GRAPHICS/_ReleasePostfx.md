---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _RELEASE_POSTFX

```c
// 0xDF7A164CC7262AF0
void _RELEASE_POSTFX(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C107E0",
 "calls": 33,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(postfx hash) -> 142910960(hash, 0x14), the slot _PLAY_POSTFX/_PRELOAD_POSTFX use; called right after _ANIMPOSTFX_STOP_STACKHASH_POSTFX on the same hash (cleanup); programs match D404; sorts after _REGISTER_GOAL_CONTEXT_CALLBACKS, before REMOVE_ALL_SHOCKING_EVENTS_OF_TYPE"
}
```
