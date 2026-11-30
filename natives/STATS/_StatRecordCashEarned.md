---
ns: STATS
aliases: ["_STAT_LOG_EVENT_INT64"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_CASH_EARNED

```c
// 0x591D551A3AEFC4CC
void _STAT_RECORD_CASH_EARNED(Hash p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044641C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_CASH_EARNED",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts stats event 0xe3 (key, int64) via 1433283e0; listener sets keyed stats and stores the value; introprologue (0x9858A1A4, 2000), shared passes the sell_shop_default price."
}
```
