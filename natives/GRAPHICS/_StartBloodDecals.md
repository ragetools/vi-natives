---
ns: GRAPHICS
aliases: ["_SET_WORLD_EFFECT_STRENGTH"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _START_BLOOD_DECALS

```c
// 0x5A8659E2BE07757A
void _START_BLOOD_DECALS(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C16D20",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143c23240 resets a global decal record for decal type 0xCA1D58F8 = joaat(\"blood\") (type lookup shared with ADD_DECAL), stores the float and sets it active, like the START_PETROL_TRAIL_DECALS record; billionairepenthouse passes 1.0. | adjudicated (new)"
}
```
