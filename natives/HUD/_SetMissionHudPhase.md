---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PHASE

```c
// 0xA13EF22DF0391F39
void _SET_MISSION_HUD_PHASE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDCF0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PHASE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int): gated setter -> FUN_1423968d0 writes int +0x178; script mirror f_A0, set from a config int at init and on a stage-change event (case 9); meaning guessed"
}
```
