---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_HOLD_TIMING

```c
// 0x500B1E24F3ADC6D1
void _SET_PLAYER_ACTION_PROMPT_HOLD_TIMING(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04507500",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_HOLD_TIMING",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445115f0 on the class-0xD5CBB7E8 action adds option type 0x81F3258C (FUN_141cbe320) then queues a two-int command; scripts pass (0, 10000..15000) after the option-flag calls"
}
```
