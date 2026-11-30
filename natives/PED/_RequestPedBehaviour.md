---
ns: PED
aliases: ["_REQUEST_PED_STATE"]
confidence: rage.tools estimate low
---
## _REQUEST_PED_BEHAVIOUR

```c
// 0x8618285D86AEC909
void _REQUEST_PED_BEHAVIOUR(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C23C0",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_PED_BEHAVIOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped component class 0x60000: allocates a new object from a pool, replaces +0x220 (old one released) and initialises it with the hash; scripts call it when _IS_PED_RUNNING_BEHAVIOUR_OF_TYPE(ped, hash) is false"
}
```
