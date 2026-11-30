---
ns: GRAPHICS
aliases: ["_GET_MOVABLE_LIGHT_INTENSITY"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_FALLOFF

```c
// 0x67EC1C807B7699DB
float _GET_MANAGED_LIGHT_FALLOFF(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045001A0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_FALLOFF",
 "estimate_confidence": "low",
 "estimate_evidence": "light record +0x4C float; gamemodes shows it as value/50*100 percent in the light editor; the setter _SET_LIGHT_INTENSITY writes +0x48, so the exact property is a guess"
}
```
