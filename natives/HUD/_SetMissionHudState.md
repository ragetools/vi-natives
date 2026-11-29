---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_STATE

```c
// 0xAB3E6B51C60B5BE5
void _SET_MISSION_HUD_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD730",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> 1444cf440 -> 142396210 mission HUD model int +0x15c (binding +0x8); scripts pass 1 or 0"
}
```
