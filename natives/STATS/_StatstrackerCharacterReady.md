---
ns: STATS
aliases: ["_STATS_SERVICE_POST_EVENT"]
confidence: rage.tools estimate low
---
## _STATSTRACKER_CHARACTER_READY

```c
// 0xBF3069C76266230D
void _STATSTRACKER_CHARACTER_READY();
```

## Research
```json
{
 "rva": "0x04464C30",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STATSTRACKER_CHARACTER_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> 143336420 takes a slot from message pool 0x148568a78 and posts an empty message to the stats service; story000 calls it right after a successful character set-up, before branching on player_lucia"
}
```
