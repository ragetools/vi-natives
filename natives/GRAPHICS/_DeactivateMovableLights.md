---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _DEACTIVATE_MOVABLE_LIGHTS

```c
// 0x901C13EBF2873B42
void _DEACTIVATE_MOVABLE_LIGHTS();
```

## Research
```json
{
 "rva": "0x044FE1C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_DEACTIVATE_MOVABLE_LIGHTS",
 "estimate_confidence": "low",
 "estimate_evidence": "(): script-light manager DAT_14a02d000: when its state is active, frees the 0x90-byte light list +0x24/+0x28 and ped list +0x3C/+0x40, resets state 0 and releases two asset requests; pair of 0x8A1A activation; gamemodes calls it before DEACTIVATE_GOAL_CONTEXT"
}
```
