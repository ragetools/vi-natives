---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _FIRE_SCRIPT_WORLD_EVENT

```c
// 0xE16D7CEF323886E4
void _FIRE_SCRIPT_WORLD_EVENT(int p0, int p1, int p2, int p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044BDFC0",
 "calls": 10180,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_FIRE_SCRIPT_WORLD_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6d10(FUN_14262c320, hash, optBool, optHash, optInt, id): -1 marks an absent field; message object (vtables 0x1462042c0/0x146204410) dispatched via FUN_140bb9650 to manager DAT_149e24d98, the same manager F307 writes; the 2-cell last argument is the 16-byte script thread id from 0x6FBAC3921B05138F, not an entity; engaged/exhausted resolve as state hashes; verb still a guess"
}
```
