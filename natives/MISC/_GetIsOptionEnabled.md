---
ns: MISC
aliases: ["_GET_IS_LOCAL_PLAYER_STATE_FLAG"]
confidence: rage.tools estimate low
---
## _GET_IS_OPTION_ENABLED

```c
// 0x453AE3B23F2C6BF2
BOOL _GET_IS_OPTION_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x03CD2210",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_OPTION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce1f40 returns byte +0x2b5 of the object vfunc +0x48 of 0x14aad3ce0+8 returns; one billionairewheelchairescape call skips SET_PED_ACCURACY when set. Only the shape is known."
}
```
