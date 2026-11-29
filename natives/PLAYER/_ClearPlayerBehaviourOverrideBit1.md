---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_BIT_1

```c
// 0x2B3D885A120B181C
void _CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_BIT_1();
```

## Research
```json
{
 "rva": "0x044FD5F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_BIT_1",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> FUN_14451b830: same local player record byte +5 &= ~0x02; sibling of 0xCC6B (bit 0x04); the one call picks it over 0xCC6B on a script flag before 0x54A7(1,0)/(2,0); no native setter of bit 0x02 found"
}
```
