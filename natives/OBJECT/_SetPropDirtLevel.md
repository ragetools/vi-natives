---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_PROP_DIRT_LEVEL

```c
// 0x5E4DAB1B523144E7
void _SET_PROP_DIRT_LEVEL(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17A10",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_PROP_DIRT_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, float) -> 144c19050: needs the entity draw handler (+0x28), gets its extension 0x15 (144f56f90 -> 1450705d0), then 14374ee60 fills it from the script-area extension 0x59 found at the entity position (145024b40, 144f93d60): RGB bytes /255 at +0x134, constants at +0x154/+0x15c, the float at +0x140; a render-side colour and amount set per area; one call passes 0.15; DIRT is a"
}
```
