---
ns: STATS
aliases: ["_STAT_TABLE_GAME_WON_SOLO"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_TABLE_GAME_SOLO

```c
// 0x23F90D5DC9C26249
void _STAT_RECORD_TABLE_GAME_SOLO(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464690",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_TABLE_GAME_SOLO",
 "estimate_confidence": "low",
 "estimate_evidence": "Calls 143334410 with fixed flags (1,0,0,1,0), same message 0xbb as 0xC42F5B30; caller only when mode is Hash(solo) and p1 == 0x69744F73."
}
```
