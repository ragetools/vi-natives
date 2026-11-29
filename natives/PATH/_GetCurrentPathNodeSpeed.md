---
ns: PATH
confidence: rage.tools estimate low
---
## _GET_CURRENT_PATH_NODE_SPEED

```c
// 0x9DD1D317E14F1501
BOOL _GET_CURRENT_PATH_NODE_SPEED(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FEEA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PATH::_GET_CURRENT_PATH_NODE_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&out) -> bool: FUN_144519cb0 takes node address DAT_14a15e2a0 (region low 16 bits < 0x12C0, index high 16), region DAT_14a9e88c0+0xC30[region], node stride 0x34, writes byte +0x2B; story000 maps out > 1 to a flag next to a speed of 80/50; byte meaning guessed; sorts before GET_CURRENT_PLAYER_ID"
}
```
