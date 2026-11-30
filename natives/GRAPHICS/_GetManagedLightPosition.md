---
ns: GRAPHICS
aliases: ["_GET_MOVABLE_LIGHT_POSITION"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_MANAGED_LIGHT_POSITION

```c
// 0x37BAD22ED3EDE178
Vector3 _GET_MANAGED_LIGHT_POSITION(int light);
```

## Parameters
* **light**:

## Return value

## Research
```json
{
 "rva": "0x04500260",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "FUN_144517760 copies the light record +0x10 vector; gamemodes reads it right before _SET_LIGHT_POSITION on the same light",
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> vec3: item +0x10 (FUN_144517760); the editor places new items halfway between GET_FINAL_RENDERED_CAM_COORD and the player"
}
```
