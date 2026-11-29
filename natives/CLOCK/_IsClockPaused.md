---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _IS_CLOCK_PAUSED

```c
// 0xE140157F368C1995
BOOL _IS_CLOCK_PAUSED();
```

## Return value

## Research
```json
{
 "rva": "0x03CD3E10",
 "calls": 36,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "returns byte DAT_1492e0031; PAUSE_CLOCK's core FUN_143ce0480 -> FUN_1429974e0 writes that byte; called next to PAUSE_CLOCK (10.7) and the clock getters; IS_CLOCK_PAUSED is in no list and sorts IS_CINEMATIC_CAM_SHAKING < it < IS_DOOR_CLOSED",
 "scripthook_vi_guess": "IS_CINEMATIC_IDLE_CAM_RENDERING",
 "scripthook_vi_confidence": "inferred-medium"
}
```
