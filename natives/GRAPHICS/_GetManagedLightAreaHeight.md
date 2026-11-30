---
ns: GRAPHICS
aliases: ["_GET_METER_FRACTION"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_AREA_HEIGHT

```c
// 0x0C1B0CE52D9F9DE1
float _GET_MANAGED_LIGHT_AREA_HEIGHT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500030",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_AREA_HEIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "light record DAT_14a02d000+0x28 (stride 0x90) +0x58 float; gamemodes shows it *100 only when light type (0x56FE) == 2 and multiplies intensity by it and +0x5C, so an area dimension"
}
```
