---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _RESET_PERSCHAR_ACTIVITY_STATE

```c
// 0x2EE5142344976F73
void _RESET_PERSCHAR_ACTIVITY_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5360",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_RESET_PERSCHAR_ACTIVITY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle -> FUN_1458da3b0: resolver FUN_140445600, object +0x38, if +0xf0 == 7 sets it to 0 and calls FUN_1413b1110; used on the player perschars (player_jason 0x072B3FF4, player_lucia 0xD058819F); state 7 not identified"
}
```
