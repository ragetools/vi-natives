---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHARACTER_MODEL_SCALE

```c
// 0xD3772573BB676DDD
float _GET_PLAYER_CHARACTER_MODEL_SCALE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86DA0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CHARACTER_MODEL_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1427ca320: character hash -> ped (145168730), appearance component 7 (1450a16e0) layers present -> archetype info 144e586e0 +0xa4 float, default 145fc6ed8"
}
```
