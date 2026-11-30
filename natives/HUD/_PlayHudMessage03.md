---
ns: HUD
aliases: ["POOL_INDEX_FROM_HANDLE"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_03

```c
// 0x4D217EB6E757EA26
Hash _PLAY_HUD_MESSAGE_03(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C18B0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_03",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f26c0: 0x80-byte message (FUN_1423c0080), +0x48 = 3, posted as type 3 via FUN_14225c3b0, returns an incrementing request id; scriptbase wrappers fill float, byte and handle fields"
}
```
