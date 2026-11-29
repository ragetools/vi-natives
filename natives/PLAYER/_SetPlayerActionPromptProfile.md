---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_PROFILE

```c
// 0xD27A4E61E75152D3
void _SET_PLAYER_ACTION_PROMPT_PROFILE(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507960",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, int64) -> FUN_144511180: class 0xD5CBB7E8 object; queues command vtable 0x146625a80 holding the 64-bit value when non-zero; scripts pass 64-bit hashes (0x8B4A24729672815F, 0x0BDC75B18758867D, 0x9F2E84B40706E0B5) after registering ON_TRIGGERED / 0x738C callbacks; must sort between PROMPT_PRIORITY (0xD4F9, 0x45078c0) and PROMPT_PROGRESS (0x45D6, 0x45079b0); noun guessed"
}
```
