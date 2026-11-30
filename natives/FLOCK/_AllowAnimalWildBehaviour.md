---
ns: FLOCK
aliases: ["_SET_ANIMAL_IS_WILD", "_ENABLE_ANIMAL_WILD_BEHAVIOUR"]
confidence: rage.tools exe-ghidra-medium
---
## _ALLOW_ANIMAL_WILD_BEHAVIOUR

```c
// 0x320C3FF45146827B
void _ALLOW_ANIMAL_WILD_BEHAVIOUR(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C05330",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(Ped, 0/1): reaches the animal component used by SET_ANIMAL_TUNING_* and sets +0xd4 to the toggle, releasing a pooled object at +0x98. A gator script sets 1 when it turns hostile and 0 later (third-party name _SET_ANIMAL_IS_WILD, which sorts outside).",
 "estimate": "FLOCK::_ENABLE_ANIMAL_WILD_BEHAVIOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, bool): 143c37710 -> animal component (144fab120)+0x18 -> 142d06a40 sets +0xd4 to 0/1 and refreshes (142d06960); conveniencestoregator turns it on with SET_ANIMAL_TUNING_BOOL_PARAM when combat starts; packet bracket ends at GET_ANIMAL_TUNING_BOOL_PARAM, but _DELETE_GRAVITY_WELL (0x3c05470) lies between, so the name breaks that anchor"
}
```
