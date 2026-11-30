---
ns: PLAYER
aliases: ["_CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_BIT_1"]
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_CONTROL

```c
// 0x2B3D885A120B181C
void _CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_CONTROL();
```

## Research
```json
{
 "rva": "0x044FD5F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_CONTROL",
 "estimate_confidence": "low",
 "estimate_evidence": "(): same local player behaviour record byte +5 &= ~0x02, sibling of 0xCC6B (bit 0x04); the one call site picks it over 0xCC6B on a script flag before clearing 0x54A7 masks; meaning of bit 2 guessed"
}
```
