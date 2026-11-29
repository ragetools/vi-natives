---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_AREA_ACTIVATION_RADIUS

```c
// 0x53367505DC197C72
float _GET_AREA_ACTIVATION_RADIUS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C191B0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_AREA_ACTIVATION_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id) -> 143c20380: area (144f1f810) float +0x84, 0 if absent; scripts compare a distance from _GET_SCRIPT_AREA_POSITION with it and pass both to a ray-sphere test (0x76517B4F83CD27C4); differs from _GET_BOUNDING_RADIUS_OF_SCRIPT_AREA (shape); bracket GET_ACTIVE_MAP_STATE < x < 08A5"
}
```
