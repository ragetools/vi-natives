---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_BIT_2

```c
// 0xCC6B9B7C4603EBF7
void _CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_BIT_2();
```

## Research
```json
{
 "rva": "0x044FD5B0",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_BEHAVIOUR_OVERRIDE_BIT_2",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> FUN_14451b850: local player record FUN_144510e60 (component FUN_144da6540 +0x10A0, +0x46D0) byte +5 &= ~0x04; 0x6BE770A989A03770 (FUN_144510ea0) sets the same bit when scripts start a script camera with 0x54A7(1/2/4,1); same record and wave-3 vocabulary as 0xDE8B / 0x54A7"
}
```
