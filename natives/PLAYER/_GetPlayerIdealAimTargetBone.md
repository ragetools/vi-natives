---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_IDEAL_AIM_TARGET_BONE

```c
// 0x71A21D7AE3FF7F6C
BOOL _GET_PLAYER_IDEAL_AIM_TARGET_BONE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04501260",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_IDEAL_AIM_TARGET_BONE",
 "estimate_confidence": "low",
 "estimate_evidence": "local player info +0x10b0 weapon object +0xf80; FUN_1440f73f0 maps the targeting data +0x1038 to a skeleton bone tag (+0x1a8 skeleton); nonzero -> out, true; scripts call it beside the aim-target getter while the ped is aiming"
}
```
