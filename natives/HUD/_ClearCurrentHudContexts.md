---
ns: HUD
aliases: ["_CLEAR_ALL_UI_STATES"]
confidence: rage.tools estimate low
---
## _CLEAR_CURRENT_HUD_CONTEXTS

```c
// 0xBAD6704308D2C74C
void _CLEAR_CURRENT_HUD_CONTEXTS();
```

## Research
```json
{
 "rva": "0x044BC7E0",
 "calls": 55,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "HUD::_CLEAR_CURRENT_HUD_CONTEXTS",
 "estimate_confidence": "low",
 "estimate_evidence": "HUD manager (shared with _SET_MISSION_HUD_SHOW_TIMER) +8 object vfunc +0x90, no args; called before 0x5759 / 0x21A8 when a screen is rebuilt and when tearing one down; noun guessed"
}
```
