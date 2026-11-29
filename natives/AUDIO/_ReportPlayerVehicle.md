---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REPORT_PLAYER_VEHICLE

```c
// 0x5F6457FA0A39DB7F
void _REPORT_PLAYER_VEHICLE();
```

## Research
```json
{
 "rva": "0x04BF80E0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_REPORT_PLAYER_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args -> 144c043e0: the local player's vehicle (1402eb370(DAT_14ab56e38, 0), 1451ad1b0 check) -> 14246a1a0 report -> 140365c60 (the queue of E97A..F625); called only while the player is wanted, before 6E1B; sorts _REMOVE_* < x < 06CF < RESET_PED_LAST_VEHICLE"
}
```
