---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_KEY_RHYTHM_PARAMS

```c
// 0x8858FA4DABAF01CF
void _SET_PLAYER_ACTION_PROMPT_KEY_RHYTHM_PARAMS(int p0, int p1, float p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04507700",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_KEY_RHYTHM_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144511300 cancels option type 0x24347ecf and queues a three-value command on the action; callers pass (6,0.5,0) and (40,1.4,15.0) next to 0x9716FF6D86EA6F24"
}
```
