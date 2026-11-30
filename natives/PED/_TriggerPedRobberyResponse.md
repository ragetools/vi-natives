---
ns: PED
confidence: rage.tools estimate low
---
## _TRIGGER_PED_ROBBERY_RESPONSE

```c
// 0xD23A06ED14825609
void _TRIGGER_PED_ROBBERY_RESPONSE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A5E0",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_TRIGGER_PED_ROBBERY_RESPONSE",
 "estimate_confidence": "low",
 "estimate_evidence": "ped component 144f013e0: hash 0 clears +0x130..+0x148, else stores hash at +0x148 and builds a response entry; set with config flags and decision makers on staged peds; sits in the robbery block; meaning guessed"
}
```
