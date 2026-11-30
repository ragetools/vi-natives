---
ns: PLAYER
aliases: ["_CLOSE_PLAYER_ACTION"]
confidence: rage.tools estimate low
---
## _CLOSE_INTERACTION_CHOICE

```c
// 0xEB7B262E17C63AED
void _CLOSE_INTERACTION_CHOICE(int p0);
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
 "estimate": "PLAYER::_CLOSE_INTERACTION_CHOICE",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction): queues {handle, command 0xF318A98E, 1} on library +0x6F90; scripts run it on every choice of a group (_GET_PLAYER_GROUP_NUM_ACTIONS, 0xCA41) just before _UNREGISTER_INTERACTION_GROUP; command unresolved"
}
```
