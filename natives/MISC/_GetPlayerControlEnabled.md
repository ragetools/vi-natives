---
ns: MISC
aliases: ["_GET_PLAYER_CHARACTER_IS_SWITCHING"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_CONTROL_ENABLED

```c
// 0xDDDB538E4C474272
BOOL _GET_PLAYER_CONTROL_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x03E86CF0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_PLAYER_CONTROL_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "returns byte global 0x1498f84a8; scripts gate player-ped work on it (photomode branch, wait loop with IS_SCREEN_FADING_IN). Meaning of the flag is a guess."
}
```
