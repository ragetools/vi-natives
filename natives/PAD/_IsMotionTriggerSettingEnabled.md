---
ns: PAD
confidence: rage.tools estimate low
---
## _IS_MOTION_TRIGGER_SETTING_ENABLED

```c
// 0xA0CB60782A68AC03
BOOL _IS_MOTION_TRIGGER_SETTING_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x04BCFA10",
 "calls": 190,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PAD::_IS_MOTION_TRIGGER_SETTING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "returns byte +0x2a4 of the control settings object (DAT_14aad3ce0 vfunc +0x48) whose +0x208 IS_LOOK_INVERTED reads; the byte switches trigger pressure thresholds; scripts store it at minigame start; setting noun guessed"
}
```
