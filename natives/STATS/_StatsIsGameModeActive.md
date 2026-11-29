---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_IS_GAME_MODE_ACTIVE

```c
// 0x964673CA0A45364F
BOOL _STATS_IS_GAME_MODE_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044648E0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "STATS::_STATS_IS_GAME_MODE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: 141c29ab0 -> 143310e00 searches the hash list at service 0x14a922f98 +8 +0x38 (count +0x60); gamemodes guards story stat reads with it; sits after 0x382F441F (_STATS_DEACTIVATE_GAME_MODE, wave 3)"
}
```
