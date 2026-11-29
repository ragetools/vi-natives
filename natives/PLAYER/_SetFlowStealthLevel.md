---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_FLOW_STEALTH_LEVEL

```c
// 0xA0F0F71565FF603E
void _SET_FLOW_STEALTH_LEVEL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3120",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_FLOW_STEALTH_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (byte) -> FUN_1444eeb10: DAT_149e24bc0 = value; its one reader FUN_140386e50 divides a perception value by (1 << level); shared.cs passes a per-player level that resets when a game-timer deadline passes; noun a guess forced by the bracket (SET_FLEEING_... < x < 0x54D9)"
}
```
