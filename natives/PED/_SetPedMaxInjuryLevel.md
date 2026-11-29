---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MAX_INJURY_LEVEL

```c
// 0xFACA287A3CDA126B
void _SET_PED_MAX_INJURY_LEVEL(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD98B0",
 "calls": 36,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MAX_INJURY_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,int<7): component 0x15 config (+0x20), FUN_144bbd250 stores +0xb0 when <= +0xb4 and refreshes; values 0..6; bracket (SET_PED_MAX_HEALTH, SET_PED_MAX_MOVE_BLEND_RATIO) forces SET_PED_MAX_[H..M]; the noun is guessed"
}
```
