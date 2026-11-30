---
ns: MISC
aliases: ["_GET_AREA_ACTIVATION_RADIUS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_AREA_BOUNDING_RADIUS

```c
// 0x53367505DC197C72
float _GET_AREA_BOUNDING_RADIUS(int area);
```

## Parameters
* **area**:

## Return value

## Research
```json
{
 "rva": "0x03C191B0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Returns float for an area; call sites use it with _GET_SCRIPT_AREA_POSITION as sphere radius in distance comparisons, and test it <= 0. | third blind reading agrees: _GET_AREA_BOUNDING_RADIUS"
}
```
