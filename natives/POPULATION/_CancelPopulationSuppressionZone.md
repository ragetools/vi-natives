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
 "estimate_evidence": "(): zeroes 0x149E25664 (countdown) and 0x149E25668 (radius) of the zone timer cancelled when the player leaves the radius; always called right after 0x3940 in the same resets; sorts after it"
}
```
