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
 "estimate_evidence": "confidence:low: returns byte +0x2a4 of the settings object (DAT_14aad3ce0 vfunc +0x48) whose +0x208 IS_LOOK_INVERTED reads; read by FUN_1436e86e0 (trigger pressure, switches threshold/clamp) and FUN_1436e9720 (stick angle from actions 0x165/0x166, atan2): an alternate-input setting; G5 IS_MOUSE_LOOK_INVERTED fits the bracket but not the readers; which setting is guessed"
}
```
