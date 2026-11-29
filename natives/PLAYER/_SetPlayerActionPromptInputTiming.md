---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_INPUT_TIMING

```c
// 0x5A42A88C8E7AD8BB
void _SET_PLAYER_ACTION_PROMPT_INPUT_TIMING(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04507550",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_INPUT_TIMING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, int, int) -> FUN_144511580: identical to 0x500B but adds option flag 0xA3084BE6 before queuing vtable 0x146625c00 {int,int}; calls (h, 0, 10000/15000); sorts after 0x500B and before PROMPT_LABEL; the flag meaning is unknown"
}
```
