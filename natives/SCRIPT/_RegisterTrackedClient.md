---
ns: SCRIPT
aliases: ["POP_PLAYER_PENDING_EVENT"]
confidence: rage.tools estimate low
---
## _REGISTER_TRACKED_CLIENT

```c
// 0xAA91E3E128F036AA
Any _REGISTER_TRACKED_CLIENT();
```

## Return value

## Research
```json
{
 "rva": "0x04505260",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "SCRIPT::_REGISTER_TRACKED_CLIENT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141aa66f0 looks up the current script thread (+0x348) in table 0x147bc4e28 and returns its object, else bumps counter 0x147bc4e50 and creates one; shared.cs stores it in a global wrapper."
}
```
