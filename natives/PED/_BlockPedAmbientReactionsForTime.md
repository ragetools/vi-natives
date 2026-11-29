---
ns: PED
confidence: rage.tools estimate low
---
## _BLOCK_PED_AMBIENT_REACTIONS_FOR_TIME

```c
// 0xF9F92877E2DC2C08
void _BLOCK_PED_AMBIENT_REACTIONS_FOR_TIME(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC6E90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_BLOCK_PED_AMBIENT_REACTIONS_FOR_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, seconds) -> 145e8f540: if > 0, component 144e591d0 -> 140aa5ab0(comp, seconds*1000) stamps the game time +0x38 and a duration; the call precedes TASK_WANDER_STANDARD on a ped leaving a vehicle; sorts before _BLOCK_PED_GETUP_FOR_TIME; what is blocked is a guess"
}
```
