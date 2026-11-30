---
ns: STATS
aliases: ["_STAT_ADD_COLLECTABLE_FOUND"]
confidence: rage.tools estimate low
---
## _STAT_ADD_MISSED_SHOT

```c
// 0xD7D9EBB90AF11F8F
void _STAT_ADD_MISSED_SHOT();
```

## Research
```json
{
 "rva": "0x044633A0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STAT_ADD_MISSED_SHOT",
 "estimate_confidence": "low",
 "estimate_evidence": "No args: posts a stats message (vtable 0x1463eede0, pool 0x148568a78); shared.story000 calls it when an item's flag bit 0 is set; wording guessed"
}
```
