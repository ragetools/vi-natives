---
ns: POPULATION
confidence: rage.tools estimate low
---
## _CANCEL_POPULATION_SUPPRESSION_TIMER

```c
// 0x39409F8B32EAC52D
void _CANCEL_POPULATION_SUPPRESSION_TIMER();
```

## Research
```json
{
 "rva": "0x044FCD40",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_CANCEL_POPULATION_SUPPRESSION_TIMER",
 "estimate_confidence": "low",
 "estimate_evidence": "(): zeroes global 0x149E25660, a millisecond countdown decremented per frame that scales ambient spawning; called with 0x9629 after CLEAR_AREA and REMOVE_ALL_SHOCKING_EVENTS on a faded-out reset; noun from the earlier estimate"
}
```
