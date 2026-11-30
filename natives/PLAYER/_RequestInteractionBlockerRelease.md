---
ns: PLAYER
aliases: ["REQUEST_PLAYER_INFO"]
confidence: rage.tools estimate low
---
## _REQUEST_INTERACTION_BLOCKER_RELEASE

```c
// 0xF29380B47E3A6801
Hash _REQUEST_INTERACTION_BLOCKER_RELEASE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04505770",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_REQUEST_INTERACTION_BLOCKER_RELEASE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144513180 marks entry id of table 0x14a02d000 (0x90 stride) released (+0x7f, +0x81 = 1) and returns how many entries remain active; gamemodes calls it then clears its stored id."
}
```
