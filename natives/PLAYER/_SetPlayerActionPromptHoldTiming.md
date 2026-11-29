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
 "estimate_evidence": "confidence:low: (interaction, int, int) -> FUN_1445115f0: class 0xD5CBB7E8 object; adds option flag 0x81F3258C through FUN_141cbe320 (the +0x6E00 queue of _ADD_INTERACTION_OPTION_FLAG) then queues command vtable 0x146625c00 with both ints; calls pass (0, 5000/10000/15000); twin of 0x5A42 (flag 0xA3084BE6); between the ACTION_POINT group setters (0x45074b0) and the PROMPT_LABEL setter 0xDA93 (0x450"
}
```
