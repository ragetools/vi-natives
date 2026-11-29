---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYER_SWITCH_TO_PERSCHAR

```c
// 0x067CE418333A1B8A
BOOL _PLAYER_SWITCH_TO_PERSCHAR(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8EAD0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_PLAYER_SWITCH_TO_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index 0 or 1, value) -> bool: indexes above 1 refused, picks record 0x1478b2730 or 0x1478b2748 and applies (1428bb960); script passes 0 and 1 with two getters of one object; word from the model estimate"
}
```
