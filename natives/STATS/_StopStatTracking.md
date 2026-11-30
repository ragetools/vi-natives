---
ns: STATS
aliases: ["SYNC_ALL_STATES"]
confidence: rage.tools estimate low
---
## _STOP_STAT_TRACKING

```c
// 0xF6859C24D3C8B80B
void _STOP_STAT_TRACKING();
```

## Research
```json
{
 "rva": "0x04464F10",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STOP_STAT_TRACKING",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> 14447bd30 posts an empty message (332e8f0) to the stats service 0x14a922f98; three scripts call it from their Method_52 override (an end/cleanup hook, Method_51 empty)"
}
```
