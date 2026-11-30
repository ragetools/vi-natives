---
ns: GRAPHICS
aliases: ["_GET_LIGHT_PRESET_MAX_INTENSITY"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_PRESET_MAX_INTENSITY

```c
// 0xF4B208C4B724634B
float _GET_MANAGED_LIGHT_PRESET_MAX_INTENSITY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045003D0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_PRESET_MAX_INTENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "preset entry +0x2B0 float; gamemodes uses it as the upper bound of the easing lerp whose result goes to _SET_LIGHT_INTENSITY"
}
```
