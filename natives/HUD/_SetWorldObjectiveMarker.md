---
ns: HUD
aliases: ["_SET_VOICE_POSITION_OVERRIDE"]
confidence: rage.tools estimate low
---
## _SET_WORLD_OBJECTIVE_MARKER

```c
// 0x77105413AE30A73F
void _SET_WORLD_OBJECTIVE_MARKER(int p0, int p1, int p2, Vector3 p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BF9750",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "HUD::_SET_WORLD_OBJECTIVE_MARKER",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, hash, hash, coords): 144341c60 frees and recreates the singletons DAT_14aa553a0/98/90 from a hash lookup (142f6a010) plus the position; scripts call it beside UILOG_SET_CACHED_OBJECTIVE with a fixed position; operation guessed"
}
```
