---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_ACTION_SYSTEM_FLAG

```c
// 0xFD4934121AAD0D2C
void _CLEAR_PLAYER_ACTION_SYSTEM_FLAG(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD400",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_ACTION_SYSTEM_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> FUN_14451b970 clears bit index of the bitset at player-action library DAT_14a9b3e18+0x1ADC; scripts pass 0 and 2 at cleanup; 0x35C0E668B47569B5 (0x4507760) is the likely setter; what the bits gate is open"
}
```
