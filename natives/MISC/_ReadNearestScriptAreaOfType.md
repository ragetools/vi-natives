---
ns: MISC
aliases: ["_QUERY_SCRIPT_AREA_AT_COORDS"]
confidence: rage.tools estimate low
---
## _READ_NEAREST_SCRIPT_AREA_OF_TYPE

```c
// 0x10117A64433BD4FA
BOOL _READ_NEAREST_SCRIPT_AREA_OF_TYPE(Vector3 p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04504890",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_READ_NEAREST_SCRIPT_AREA_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "For type < 10 finds the nearest script area at the coords whose extension 0x91 has that type, writes its id (+0x14) and extension data to the out struct and returns true; scripts query types 1, 7, 8 at the player's coords."
}
```
