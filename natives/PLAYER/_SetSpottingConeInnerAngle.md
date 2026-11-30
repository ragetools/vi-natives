---
ns: PLAYER
aliases: ["_SET_SPOT_LIGHT_INNER_CONE_ANGLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SPOTTING_CONE_INNER_ANGLE

```c
// 0x58ED5B3D7759DB80
void _SET_SPOTTING_CONE_INNER_ANGLE(int player, float angle);
```

## Parameters
* **player**:
* **angle**:

## Research
```json
{
 "rva": "0x04508BC0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Stores radians converted to degrees at +0x60 of the 0x90-stride per-player record with flag +0x81. Scripts pass 30 degrees (0x3F060A92) with its sibling at +0x64 holding 60 degrees, so inner then outer. | third blind reading agrees: _SET_SPOTLIGHT_INNER_CONE_ANGLE"
}
```
