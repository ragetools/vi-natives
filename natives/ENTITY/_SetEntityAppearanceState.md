---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_APPEARANCE_STATE

```c
// 0x03281C279D719709
void _SET_ENTITY_APPEARANCE_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C130B0",
 "calls": 43,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_APPEARANCE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash): FUN_14006cfb0 -> FUN_140342d20 stores the hash at +0x4c of the entity component found by FUN_145162130 (type-table byte +0x60), clears +0x56, and for objects (type 4) reapplies it to the children in +0x30/+0x2c; literal 0x077E9145 = \"off\"; scripts set it right before _SET_ENTITY_LIGHTS_ENABLED and SET_ENTITY_LOD_DIST; unordered bracket, taken as SET_ENTITY_AS_NO_LON"
}
```
