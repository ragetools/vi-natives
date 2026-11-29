---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRIGGER_SCRIPTED_REQUEST

```c
// 0x16C336425232BA14
BOOL _TRIGGER_SCRIPTED_REQUEST(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04509530",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_TRIGGER_SCRIPTED_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct* {int id, byte, byte}) -> bool: FUN_14450f560 builds a request (FUN_143d58f10) with the id, flag 1 and the two bytes and submits it (FUN_143d5dcb0); the story script passes {p0->f_7C, 0, 0}; sorts before the TRY_GET_ block"
}
```
