---
ns: MISC
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPT_AREA_ENTITY_TRIGGER

```c
// 0x3416604EA3AAF407
void _REGISTER_SCRIPT_AREA_ENTITY_TRIGGER(int p0, int p1, int p2, Entity p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03C1A1C0",
 "calls": 589,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "MISC::_REGISTER_SCRIPT_AREA_ENTITY_TRIGGER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: renamed for order: in the 0x3c18720 run the second half (from 0x3c1a050) pairs L..U verbs with their opposites (gamemode content activate 0x3c1a050 / deactivate 0x3c1a920, this 0x3c1a1c0 / its clear 0x3354 at 0x3c1a980), so a C- or A- verb cannot hold here; code unchanged: {current script, key} + area + entity -> 142b00cc0"
}
```
