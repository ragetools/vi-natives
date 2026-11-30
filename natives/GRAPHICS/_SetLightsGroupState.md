---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHTS_GROUP_STATE

```c
// 0xD8D86CF6ABAE9BD1
void _SET_LIGHTS_GROUP_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15570",
 "calls": 286,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHTS_GROUP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Validates the group hash in a hash map and queues message 0x262 (group, state); reaches 0x1407c11b0 like _SET_LIGHTS_COLOR/INTENSITY/RANGE_FOR_ENTITY and sorts between them. 286 calls with literal hashes."
}
```
