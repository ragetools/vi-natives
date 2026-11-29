---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _CAM_SET_GAMEPLAY_WORLD_HEADING

```c
// 0x224E1DBA852E7778
void _CAM_SET_GAMEPLAY_WORLD_HEADING(float p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CCDC30",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(heading, rate, bool): 143ceab80 -> 14422cd30(heading, rate, 0, bool, 0), the heading setter that 0xE18B (heading and pitch) also calls; scripts pass world headings in radians wrapped by 2pi and reuse the value for the player heading; after _CAM_SET_GAMEPLAY_RELATIVE_HEADING_AND_PITCH, so not ..._HEADING; WORLD is a choice"
}
```
