---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_CLEAR_PLACED_PERSCHARS

```c
// 0x5CC0CC02DE7DCDBB
void _POPULATION_CLEAR_PLACED_PERSCHARS();
```

## Research
```json
{
 "rva": "0x04BD3620",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_POPULATION_CLEAR_PLACED_PERSCHARS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk 1428660e0 on manager DAT_14a4b9c50 (the pop-multiplier manager wave 3 found for REMOVE_POP_MULTIPLIER_AREA): toggles +0x2b1 and for slots +0x298/+0x290 releases the record (+0x88 id, +0x19a child via 140e8f270, perschar-like children +0x130/+0x138) through 140e90730, then resets +0x250; story000 calls it after releasing the partner perschar's ownership; block PLAY_FACIA"
}
```
