---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_INTERACTION_PROGRESS

```c
// 0x78981250A8645F75
float _GET_LOCAL_PLAYER_INTERACTION_PROGRESS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFBA0",
 "calls": 236,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_INTERACTION_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle, class 0xD5CBB7E8) -> float: -1 unless +0x28 == 3, else +0x5F8 when +0x5FC == 1, else component 0xD4472091 +0x14; must sort after GET_LOCAL_PLAYER_GAMEPAD_AIM_STATE (0x44ffb50, itself only model-verified), so GET_INTERACTION_* cannot be used; no new evidence, unsettled"
}
```
