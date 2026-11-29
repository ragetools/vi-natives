---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLOSE_PLAYER_ACTION

```c
// 0xEB7B262E17C63AED
void _CLOSE_PLAYER_ACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD270",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLOSE_PLAYER_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player action -> FUN_1436d9000 queues (action, command 0xF318A98E, 1) at library +0x6F90; scripts run it on every action of a group (count 0x446D, index 0xCA41) before 0xD00BBC05BA38C563 frees the group and before 0x00F6E2618E1D85F7 unregisters an action; command hash not resolved"
}
```
