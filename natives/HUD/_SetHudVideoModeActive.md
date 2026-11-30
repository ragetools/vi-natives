---
ns: HUD
aliases: ["_SET_CAN_PLAYER_START_INTERACTIONS"]
confidence: rage.tools estimate low
---
## _SET_HUD_VIDEO_MODE_ACTIVE

```c
// 0xA9E47CBABF8E33DD
void _SET_HUD_VIDEO_MODE_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506300",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_HUD_VIDEO_MODE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): writes global 0x146D318A4 that FUN_142846870 requires to be 1 before starting; scripts set 0 during sequences and 1 in cleanup, opposite to 0xE517"
}
```
