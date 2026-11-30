---
ns: ANIMSCENE
aliases: ["_AUDIO_TRACK_IS_AVAILABLE"]
confidence: rage.tools exe-ghidra-consensus
---
## _CAN_CREATE_ANIM_SCENE

```c
// 0xEE566962A01B2640
BOOL _CAN_CREATE_ANIM_SCENE(Hash animScene);
```

## Parameters
* **animScene**:

## Return value

## Research
```json
{
 "rva": "0x04BF2660",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Looks a hash up in an asset map and tests its valid bit (false when the pool is full); scripts call it with a hash and then CREATE_ANIM_SCENE with the same hash only if true. | blind second reading: _CAN_CREATE_ANIM_SCENE"
}
```
