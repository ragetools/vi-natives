---
ns: STATS
aliases: ["_STATS_IS_GAME_MODE_ACTIVE"]
confidence: rage.tools exe-ghidra-medium
---
## _STAT_MODE_IS_ACTIVE

```c
// 0x964673CA0A45364F
BOOL _STAT_MODE_IS_ACTIVE(Hash gameMode);
```

## Parameters
* **gameMode**:

## Return value

## Research
```json
{
 "rva": "0x044648E0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> bool: 145e51950 searches the hash list at service 0x14a922f98 +0x40 (count +0x68) and returns whether the hash is present; gamemodes guards mode-specific stat writes with it",
 "estimate": "STATS::_STATS_IS_GAME_MODE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: 141c29ab0 -> 143310e00 searches the hash list at service 0x14a922f98 +8 +0x38 (count +0x60); gamemodes guards story stat reads with it; sits after 0x382F441F (_STATS_DEACTIVATE_GAME_MODE, wave 3)"
}
```
