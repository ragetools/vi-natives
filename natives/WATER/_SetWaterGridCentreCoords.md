---
ns: WATER
confidence: rage.tools estimate low
---
## _SET_WATER_GRID_CENTRE_COORDS

```c
// 0x0FFFC09603F21411
void _SET_WATER_GRID_CENTRE_COORDS(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A952C0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "WATER::_SET_WATER_GRID_CENTRE_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes global mode = 4 and a 2D point (two floats packed in one cell, e.g. -2825.8, 6878.9) read by a per-update grid reader that otherwise follows the camera; sibling 0x0FFFD sets mode 2 with an entity. Subsystem is a guess."
}
```
