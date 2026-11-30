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
 "estimate_evidence": "FUN_144511580, twin of 0x500B1E24F3ADC6D1 with option type 0xA3084BE6, queues command 0x146625c00 {int,int}; scripts pass (0, 7000..15000) on club/story interactions"
}
```
