---
ns: OBJECT
confidence: rage.tools estimate low
---
## _ACTIVATE_OBJECT_PHYSICS_COMPONENT

```c
// 0x2A165B97AEDD7CE4
void _ACTIVATE_OBJECT_PHYSICS_COMPONENT(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C12450",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_ACTIVATE_OBJECT_PHYSICS_COMPONENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object (CObject 0x9CEC50B6, 14133bbd0) -> 144c22dd0: if the object component from 145567960 (144e98ba0 +0xb0) exists -> 1438d7c70(comp, obj, -1.0f), else sets bit 0x10 at +0x307 of component 0xa (144dd11e0); billionairefun calls it after ACTIVATE_PHYSICS, SET_ENTITY_LIGHTS_ENABLED and SET_ENTITY_LOD_DIST; first handler of the OBJECT/MOBILE/NETWORK run, before _CAN_PED_ENTER_MOBILE_"
}
```
