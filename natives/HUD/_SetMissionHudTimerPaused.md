---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TIMER_PAUSED

```c
// 0xB819FB65FCC30E80
void _SET_MISSION_HUD_TIMER_PAUSED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD820",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TIMER_PAUSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 1444cf3e0 -> 1423969d0 mission HUD model byte +0x198 (binding +0x108); scripts mirror a struct flag f_6C into it; name follows the earlier estimate"
}
```
