---
ns: ENTITY
confidence: rage.tools estimate low
---
## _UPDATE_ENTITY_BURN_RATE

```c
// 0x13271B19192BEE83
void _UPDATE_ENTITY_BURN_RATE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96BA0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_UPDATE_ENTITY_BURN_RATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, float) -> 144a98d90: object, or a ped's held object (144310e90), component 14523f870, sub-record 0xF8C4FCF4 (145050850) float +0x94; 0xD24B (low _UPDATE_ENTITY_BURN_LEVEL) writes +0x9c of the same sub-record; shared.story000 decays the value by 0.9 while setting blackboard \"struggle\"/\"Tired\"; word copied from the neighbour"
}
```
