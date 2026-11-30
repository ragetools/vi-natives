---
ns: HUD
aliases: ["_SET_BLIP_SUPPRESSION_AREA"]
confidence: rage.tools estimate low
---
## _SET_COMPASS_OBJECTIVE_AREA

```c
// 0x100DBD1AE690A29E
void _SET_COMPASS_OBJECTIVE_AREA(Vector3 p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2B10",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "HUD::_SET_COMPASS_OBJECTIVE_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes a vector at +0x40 and a float at +0x50 of the blip-type manager 1474f8b28 (the one 0xF2E4 edits) and notifies its listener; scripts call it with a non-default coord just before 0xF2E4(type, 1)"
}
```
