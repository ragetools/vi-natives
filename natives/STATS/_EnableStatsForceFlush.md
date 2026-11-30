---
ns: STATS
aliases: ["_ENQUEUE_ITEM_REFRESH"]
confidence: rage.tools estimate low
---
## _ENABLE_STATS_FORCE_FLUSH

```c
// 0x90A63DCA0338789C
void _ENABLE_STATS_FORCE_FLUSH();
```

## Research
```json
{
 "rva": "0x0445D570",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_ENABLE_STATS_FORCE_FLUSH",
 "estimate_confidence": "low",
 "estimate_evidence": "(): only sets global 1485687c0 = 1 (1444870a0), a one-shot flag consumed elsewhere (0x3DEF4CA9); called in mission cleanups (clubvideo, introprologue) after prompt/postfx release; noun guessed"
}
```
