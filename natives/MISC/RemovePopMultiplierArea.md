---
ns: MISC
confidence: rage.tools estimate medium
---
## REMOVE_POP_MULTIPLIER_AREA

```c
// 0xB7E47CDFD0425CF1
void REMOVE_POP_MULTIPLIER_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD46B0",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::REMOVE_POP_MULTIPLIER_AREA",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: int id -> thunk_FUN_145c126d0 -> FUN_141e01270(manager DAT_14a4b9c50, id); the id comes from 0xA9B6118CA4C44E16 (8 cells, same manager via FUN_145c20280), shipped as ADD_SCENARIO_BLOCKING_AREA but sorted like ADD_POP_MULTIPLIER_AREA (REMOVE_SCENARIO_BLOCKING_AREA is another handler, 0x4460ED0); GTA V name sorts in REMOVE_PED_STAY_OUT_VOLUME..REMOVE_RELATIONSHIP_GROUP; GTA V's secon"
}
```
