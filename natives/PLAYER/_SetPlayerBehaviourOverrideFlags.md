---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_BEHAVIOUR_OVERRIDE_FLAGS

```c
// 0x54A7A9BEF9C3D1B2
void _SET_PLAYER_BEHAVIOUR_OVERRIDE_FLAGS(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507C70",
 "calls": 53,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_BEHAVIOUR_OVERRIDE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144510e30: same local player record byte +4 |= mask or &= ~mask; calls pass masks 1, 2, 4, 8 and clear all four at cleanup; meaning of the flags unknown"
}
```
