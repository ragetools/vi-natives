---
ns: PED
aliases: ["_LOCK_PED_STAT"]
confidence: rage.tools estimate low
---
## _LOAD_PED_DEFAULT_PROPS

```c
// 0x75136DAA2702537E
void _LOAD_PED_DEFAULT_PROPS(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD2670",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_LOAD_PED_DEFAULT_PROPS",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes the ped's character id (component +0x58), finds its entry in a sorted 0x948-byte table and copies its slot values into the ped's component (+0x188, +0x1a0, ... stride 0x18); helpers shared with KNOCK_OFF_PED_PROP. One gamemodes call. Noun is a guess."
}
```
