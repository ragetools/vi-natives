---
ns: MISC
confidence: rage.tools estimate low
---
## _EVOLVE_PLAYER_DIRT_LEVELS

```c
// 0x1C1C58030AAA1665
BOOL _EVOLVE_PLAYER_DIRT_LEVELS(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E83FA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_EVOLVE_PLAYER_DIRT_LEVELS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1427c9b70: same player-character record as BC7A; per key, if level<5 and (now-last change)>=arg1 increments level and re-stamps; script passes 86400+x; counterpart of BC7A; noun guessed"
}
```
