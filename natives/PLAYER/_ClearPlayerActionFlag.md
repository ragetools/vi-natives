---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_ACTION_FLAG

```c
// 0x485EF7B40D5F9D9C
void _CLEAR_PLAYER_ACTION_FLAG(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD180",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_ACTION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player action (FUN_1409e4c30, class 0xD5CBB7E8 = joaat CPlayerAction): clears bit 3 (0x08) of +0x8C; scripts call it on actions in a script-side mask, beside 0x2BE0 (clear-group bit 1) and 0xEDDAD55304277265; bit meaning unknown, sorts right before CLEAR_PLAYER_INTERACTIVE_FOCUS"
}
```
