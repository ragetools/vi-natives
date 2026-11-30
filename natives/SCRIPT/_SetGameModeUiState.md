---
ns: SCRIPT
aliases: ["_SET_TRANSITION_BUSY_STATE"]
confidence: rage.tools estimate low
---
## _SET_GAME_MODE_UI_STATE

```c
// 0xA8A34E5AC8A36D95
void _SET_GAME_MODE_UI_STATE(Any p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17AD0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_GAME_MODE_UI_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: handler takes the script lock and returns, arguments unused; gamemodes calls it (0,0)/(1,0) on a transition path near busy-spinner calls; name from context only"
}
```
