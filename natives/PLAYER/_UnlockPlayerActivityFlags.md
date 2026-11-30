---
ns: PLAYER
aliases: ["UNREGISTER_PLAYER_ACTIVITY"]
confidence: rage.tools estimate low
---
## _UNLOCK_PLAYER_ACTIVITY_FLAGS

```c
// 0xC0A47B91D6754971
void _UNLOCK_PLAYER_ACTIVITY_FLAGS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A4B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNLOCK_PLAYER_ACTIVITY_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450d360: global object 0x14a94b7a8, clears the given bits of the mask at +0x178 (mask &= ~flags); story script calls it with 2048 when its ref counter falls to 0."
}
```
