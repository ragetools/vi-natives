---
ns: FLOCK
aliases: ["_SET_ANIMAL_IS_WILD"]
confidence: rage.tools estimate low
---
## _ENABLE_ANIMAL_WILD_BEHAVIOUR

```c
// 0x320C3FF45146827B
void _ENABLE_ANIMAL_WILD_BEHAVIOUR(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05330",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "FLOCK::_ENABLE_ANIMAL_WILD_BEHAVIOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, bool): 143c37710 -> animal component (144fab120)+0x18 -> 142d06a40 sets +0xd4 to 0/1 and refreshes (142d06960); conveniencestoregator turns it on with SET_ANIMAL_TUNING_BOOL_PARAM when combat starts; packet bracket ends at GET_ANIMAL_TUNING_BOOL_PARAM, but _DELETE_GRAVITY_WELL (0x3c05470) lies between, so the name breaks that anchor"
}
```
