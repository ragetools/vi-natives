---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_ALLOW_PLAYER_ACTION_VERB

```c
// 0xF4450B5400C2BB2D
void _SET_ALLOW_PLAYER_ACTION_VERB(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505F60",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_ALLOW_PLAYER_ACTION_VERB",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash): inserts the hash into the interaction library set +0x7C98 (if absent) with byte +4 = 1; one way; scripts pass 0x705A67CF/0x86466347 (also an action passed to 0xA484) after ActivateContext"
}
```
