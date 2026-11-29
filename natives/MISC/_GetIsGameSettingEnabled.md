---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IS_GAME_SETTING_ENABLED

```c
// 0xAF1BDB6B235E0019
BOOL _GET_IS_GAME_SETTING_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044BE950",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_GAME_SETTING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_145e53650: byte +0x375 of the user settings object (vfunc +0x48 of DAT_14aad3ce0+8, the object IS_LOOK_INVERTED reads); one call site returns early when false; the next getters read +0x376..+0x384 of the same object; sorts before GET_IS_PED_AIMING_IN_THE_AIR (0x44be9a0); which setting is unknown"
}
```
