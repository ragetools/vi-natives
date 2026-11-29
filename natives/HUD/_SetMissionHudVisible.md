---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_VISIBLE

```c
// 0x0A0B3C3BB7F62F27
void _SET_MISSION_HUD_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD6E0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 1444cf460 -> 142396110 mission HUD model byte +0x188 (binding +0x18); scripts pass a struct byte they just cleared; meaning guessed"
}
```
