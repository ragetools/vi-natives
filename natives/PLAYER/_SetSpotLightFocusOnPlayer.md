---
ns: PLAYER
aliases: ["_SET_SHOW_INFO_CARD", "_SET_SPOT_LIGHT_BLOCKED_FOR_PLAYER"]
confidence: rage.tools estimate low
---
## _SET_SPOT_LIGHT_FOCUS_ON_PLAYER

```c
// 0x4C0C8FDC23977D64
void _SET_SPOT_LIGHT_FOCUS_ON_PLAYER(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508AF0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_SPOT_LIGHT_FOCUS_ON_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "player-info +0xf75 = bool; scripts set 1 at a scene/info-card start (with an animpostfx) and 0 at its end, next to _CLEAR_PLAYER_INTERACTIVE_FOCUS; dump name _SET_SHOW_INFO_CARD does not sort in this window"
}
```
