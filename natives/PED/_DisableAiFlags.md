---
ns: PED
aliases: ["_DISABLE_AMBIENT_EVENT_RESPONSE_FLAGS"]
confidence: rage.tools estimate low
---
## _DISABLE_AI_FLAGS

```c
// 0x5885467E66E0494D
void _DISABLE_AI_FLAGS(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC9470",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_DISABLE_AI_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "ORs flags&0xff into +0x37c of the ped's decision-maker component (FUN_144fdf400 +0x6440); scripts pass 7 or 1 while making peds inert, next to SET_BLOCKING_OF_NON_TEMPORARY_EVENTS and _SUPPRESS_PED_EVENT_TYPE"
}
```
