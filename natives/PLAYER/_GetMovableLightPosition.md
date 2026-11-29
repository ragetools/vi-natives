---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MOVABLE_LIGHT_POSITION

```c
// 0x37BAD22ED3EDE178
Entity _GET_MOVABLE_LIGHT_POSITION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500260",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> vec3: item +0x10 (FUN_144517760); the editor places new items halfway between GET_FINAL_RENDERED_CAM_COORD and the player"
}
```
