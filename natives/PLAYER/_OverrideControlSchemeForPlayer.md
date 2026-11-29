---
ns: PLAYER
confidence: rage.tools estimate low
---
## _OVERRIDE_CONTROL_SCHEME_FOR_PLAYER

```c
// 0xEE600F22A0657B1F
void _OVERRIDE_CONTROL_SCHEME_FOR_PLAYER(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504150",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_OVERRIDE_CONTROL_SCHEME_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, int) -> void: FUN_144514e70 takes the player ped component (FUN_144da6540) +0x10c8 object and, when its byte +0x16bc has bit 0x40, calls FUN_14352e820(obj, value); two calls with GET_PLAYER_INDEX; what the value selects is unknown; after _MODIFY_PLAYER_UI_PROMPT, before 0x0CF3"
}
```
