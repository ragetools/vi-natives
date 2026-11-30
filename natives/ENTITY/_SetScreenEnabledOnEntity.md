---
ns: ENTITY
aliases: ["_SET_VISUAL_OVERRIDE_ON_ENTITY"]
confidence: rage.tools estimate low
---
## _SET_SCREEN_ENABLED_ON_ENTITY

```c
// 0x86F7B27E53A30C34
void _SET_SCREEN_ENABLED_ON_ENTITY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16C50",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SCREEN_ENABLED_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "143c23280: entity -> pool id; under lock 0x147663cc0 finds/adds its record (14260cc00) and stores BOOL at +0x14; shared.cs sets 1 when a UI app is shown on the entity and 0 when it closes; map-entity twin is 0xBF35"
}
```
