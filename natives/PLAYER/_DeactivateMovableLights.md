---
ns: PLAYER
confidence: rage.tools estimate low
---
## _DEACTIVATE_MOVABLE_LIGHTS

```c
// 0x901C13EBF2873B42
void _DEACTIVATE_MOVABLE_LIGHTS();
```

## Research
```json
{
 "rva": "0x044FE1C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_DEACTIVATE_MOVABLE_LIGHTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> FUN_14451a5f0: manager DAT_14a02d000, if state == 2 (FUN_144eec1e0) FUN_142361f20 tears it down (frees the 0x90-byte lists +0x24/+0x28 and +0x3C/+0x40, state 0); pair of 0x8A1A5522F534D835 (ACTIVATE_ range, FUN_142361ee0 sets state 1) and 0xF43518F1377A2AB1 (IS_ range); gamemodes calls it then DEACTIVATE_GOAL_CONTEXT(0xB4DF29D2); items have position, RGBA colour and intensity"
}
```
