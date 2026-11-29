---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_HOLD_PROGRESS

```c
// 0xBF38FE57EEE3BFBE
float _GET_PLAYER_HOLD_PROGRESS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501100",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_HOLD_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player action -> float: dispatch on type +0x28: 3 -> FUN_144516f10 (handler of 0x78981250A8645F75), 6 -> FUN_144516e20 (handler of 0x1B7E), else -1.0; i.e. the progress of either action kind; word HOLD only to sort between 0xADD2 and GET_PLAYER_ID_FROM_PED"
}
```
