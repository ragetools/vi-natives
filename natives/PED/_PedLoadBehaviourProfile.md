---
ns: PED
confidence: rage.tools estimate low
---
## _PED_LOAD_BEHAVIOUR_PROFILE

```c
// 0x192B8E7233431AB2
void _PED_LOAD_BEHAVIOUR_PROFILE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD2D60",
 "calls": 175,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_PED_LOAD_BEHAVIOUR_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash): FUN_142967da0(comp,hash) looks the hash up (FUN_1431ad630) or queues command 0x20021; set up beside SET_PED_COMBAT_ATTRIBUTES; sorts before the shipped _PED_APPLY_SPEECH_RELATIONSHIP, which this name breaks, but that name is on the suspect list; what the hash names is unknown"
}
```
