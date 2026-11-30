---
ns: MISC
confidence: rage.tools estimate low
---
## _PROCESS_GAME_MODE_REQUEST

```c
// 0x505C1435D0F8B556
Hash _PROCESS_GAME_MODE_REQUEST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0FE80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_PROCESS_GAME_MODE_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "on the game mode manager DAT_14aae3b70: 0 or the current hash keeps mode +0x40, else looks up and switches config (142afca30/142afcae0); runs the request state machine +0x74/+0x7c and returns 0..3; scripts switch on the result"
}
```
