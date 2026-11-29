---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_LOCAL_PHASE_OFFSET_FOR_ENTITY

```c
// 0x65813967860DE210
void _SET_LOCAL_PHASE_OFFSET_FOR_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C156E0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_LOCAL_PHASE_OFFSET_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int): FUN_143c24b40 -> object FUN_143c24b80 -> FUN_14374b3b0: when index < DAT_148f235dc, +300 = FUN_14374b2c0(index) - (+0x128) and +0x228 = 1 (dirty); robbergetvehicle passes 46; what the table indexes is unknown; sorts after _SET_LIQUID_LEVEL_FOR_ENTITY, before 4601"
}
```
