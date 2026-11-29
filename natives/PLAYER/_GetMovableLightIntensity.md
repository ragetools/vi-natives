---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MOVABLE_LIGHT_INTENSITY

```c
// 0x67EC1C807B7699DB
float _GET_MOVABLE_LIGHT_INTENSITY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045001A0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_INTENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> float: item +0x4C; gamemodes shows it as value/50*100 percent beside the colour editor"
}
```
