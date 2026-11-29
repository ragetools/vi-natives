---
ns: PLAYER
confidence: rage.tools estimate low
---
## _INHIBIT_PLAYER_CRIMES_THIS_FRAME

```c
// 0xAE493F570ABD521B
void _INHIBIT_PLAYER_CRIMES_THIS_FRAME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502890",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_INHIBIT_PLAYER_CRIMES_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> void: FUN_144515dc0 sets bit 0x10 of local player info +0x10a0 +0x14, the object that holds the player driving-offence timers; scripts call it each frame with the *_DENSITY_MULTIPLIER_THIS_FRAME setters and _SET_CUSTOM_LAW_DISPATCH_RESPONSE; nothing clears it here"
}
```
