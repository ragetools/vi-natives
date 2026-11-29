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
 "estimate_evidence": "confidence:low: (): zeroes 0x149e25660, a millisecond countdown decremented per frame (FUN_140c22cd0) and raised from entity event durations (FUN_140833d90 +0x94); while it runs FUN_140040580 scales a population multiplier; scripts call it with 0x9629 right after REMOVE_SHOCKING_EVENT_SPAWN_BLOCKING_AREAS / REMOVE_ALL_SHOCKING_EVENTS on fade-out and respawn"
}
```
