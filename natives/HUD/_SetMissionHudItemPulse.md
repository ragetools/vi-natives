---
ns: HUD
aliases: ["_SET_MISSION_HUD_VISIBLE"]
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_PULSE

```c
// 0x0A0B3C3BB7F62F27
void _SET_MISSION_HUD_ITEM_PULSE(BOOL p0);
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
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_PULSE",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> 1444cf460 -> 142396110 mission HUD model byte +0x188 (binding +0x18); bankheist clears a struct byte and passes it right before setting the 0x2393 meter to 1.0. Meaning guessed."
}
```
