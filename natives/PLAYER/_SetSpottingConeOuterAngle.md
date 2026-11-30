---
ns: PLAYER
aliases: ["_SET_SPOT_LIGHT_OUTER_CONE_ANGLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SPOTTING_CONE_OUTER_ANGLE

```c
// 0x7F915646B0FA53CA
void _SET_SPOTTING_CONE_OUTER_ANGLE(int player, float angle);
```

## Parameters
* **player**:
* **angle**:

## Research
```json
{
 "rva": "0x04508C10",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Stores radians converted to degrees at +0x64 of the per-player record and sets flag +0x80. Called with 60 degrees (0x3F860A92) after the +0x60 sibling got 30 degrees, so the wider angle. | third blind reading agrees: _SET_SPOTLIGHT_OUTER_CONE_ANGLE"
}
```
