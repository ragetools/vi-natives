---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_BOUNDING_RADIUS_OF_SCRIPT_AREA

```c
// 0x8F093A0F13461EC2
float _GET_BOUNDING_RADIUS_OF_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C194B0",
 "calls": 31,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "142082fd0: area 144f1f810(id) -> float +0x88 (0 if absent), stored beside the +0x90/+0xA0 vectors of 0x6C01; scripts add 50.0 to it as a distance around the area"
}
```
