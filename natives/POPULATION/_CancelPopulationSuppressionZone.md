---
ns: POPULATION
confidence: rage.tools estimate low
---
## _CANCEL_POPULATION_SUPPRESSION_ZONE

```c
// 0x96291E167A78F88C
void _CANCEL_POPULATION_SUPPRESSION_ZONE();
```

## Research
```json
{
 "rva": "0x044FCD80",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_CANCEL_POPULATION_SUPPRESSION_ZONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): zeroes 0x149e25664 (countdown) and 0x149e25668 (radius) of the zone timer FUN_1413b64b0 cancels when the player leaves the radius around 0x149274000 (set by FUN_1456db0a0); always called right after 0x3940"
}
```
