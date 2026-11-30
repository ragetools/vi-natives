---
ns: ENTITY
aliases: ["_SET_LOCAL_PHASE_OFFSET_FOR_ENTITY"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_LIVERY_TINT_INDEX_FOR_ENTITY

```c
// 0x65813967860DE210
void _SET_LIVERY_TINT_INDEX_FOR_ENTITY(Entity p0, int tintIndex);
```

## Parameters
* **p0**:
* **tintIndex**:

## Research
```json
{
 "rva": "0x03C156E0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "finds the entity's type-0x11 extension, bounds index by the tint palette count and stores palette coordinate (FUN_14374b2c0, shared with SET_OBJECT_TINT_INDEX) minus base at +300, dirty +0x228; scripts pass ITEMDATABASE item tint index",
 "estimate": "ENTITY::_SET_LOCAL_PHASE_OFFSET_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int): FUN_143c24b40 -> object FUN_143c24b80 -> FUN_14374b3b0: when index < DAT_148f235dc, +300 = FUN_14374b2c0(index) - (+0x128) and +0x228 = 1 (dirty); robbergetvehicle passes 46; what the table indexes is unknown; sorts after _SET_LIQUID_LEVEL_FOR_ENTITY, before 4601"
}
```
