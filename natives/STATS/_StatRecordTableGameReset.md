---
ns: STATS
aliases: ["_STAT_TABLE_GAME_RESET"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_TABLE_GAME_RESET

```c
// 0xFB870C704E8CBA5D
void _STAT_RECORD_TABLE_GAME_RESET();
```

## Research
```json
{
 "rva": "0x04464650",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_TABLE_GAME_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "No args; 1433345a0 posts empty stats event 0xbc; 0x9EDAAB12 calls it when flag 16384 is set without 32, then clears 16384."
}
```
