---
ns: PED
aliases: ["_REQUEST_GESTURE_TOWARDS_ENTITY"]
confidence: rage.tools estimate low
---
## _REQUEST_PED_REACTION_TO_ENTITY

```c
// 0x13CB5954F167AFCE
void _REQUEST_PED_REACTION_TO_ENTITY(Entity p0, int p1, Entity p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD4830",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_PED_REACTION_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,hash,entity,float) -> 144be50f0: needs move component, computes heading ped->entity from +0x70 positions (atan2, wrap 2pi) and writes move param 0xAB; script passes 0x551FFE92 and -90.0; shares move helpers with IS_PED_STILL; noun guessed, sorts after _REQUEST_PED_EMOTIONAL_PRESET"
}
```
