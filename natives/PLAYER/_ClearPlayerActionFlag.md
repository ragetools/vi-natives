---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_ACTION_FLAG

```c
// 0x485EF7B40D5F9D9C
void _CLEAR_PLAYER_ACTION_FLAG(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD180",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_ACTION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction): CPlayerAction handle (class joaat 0xD5CBB7E8) byte +0x8C &= ~0x08; scripts call it after option flags and before _REGISTER_INTERACTION_ON_TRIGGERED; which flag is bit 3 is unknown"
}
```
