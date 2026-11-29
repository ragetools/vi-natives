---
ns: PAD
confidence: rage.tools estimate low
---
## GET_IS_USING_ALTERNATE_HANDBRAKE

```c
// 0x9914C97A3B571487
int GET_IS_USING_ALTERNATE_HANDBRAKE();
```

## Return value

## Research
```json
{
 "rva": "0x044FFAA0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PAD::GET_IS_USING_ALTERNATE_HANDBRAKE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: FUN_144517d20 returns +0x8 of the same settings struct; read together with 0xECFE and the two aim-state natives; DRIVEBY < HANDBRAKE matches address order; the setting identity is a guess"
}
```
