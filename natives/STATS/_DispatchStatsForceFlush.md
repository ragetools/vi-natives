---
ns: STATS
aliases: ["_DISPATCH_PENDING_ITEM_REFRESH"]
confidence: rage.tools estimate low
---
## _DISPATCH_STATS_FORCE_FLUSH

```c
// 0x3DEF4CA9E27DFDD0
void _DISPATCH_STATS_FORCE_FLUSH();
```

## Research
```json
{
 "rva": "0x0445D300",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_DISPATCH_STATS_FORCE_FLUSH",
 "estimate_confidence": "low",
 "estimate_evidence": "if the pending byte 1485687c0 is set and manager 14a922f98 exists, sets its +0x2032 flag; always clears the byte; same manager as 0xF59D"
}
```
