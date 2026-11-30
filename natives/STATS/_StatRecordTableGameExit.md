---
ns: STATS
aliases: ["_STAT_TABLE_GAME_EXIT"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_TABLE_GAME_EXIT

```c
// 0x92401802BD470FED
void _STAT_RECORD_TABLE_GAME_EXIT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464600",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_TABLE_GAME_EXIT",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts stats event 0xba via 143334350; 0x9EDAAB12 passes the table game HashString during cleanup (after TASK_CLEAR_LOOK_AT)."
}
```
