---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_STATUS_TIMER

```c
// 0x6880512C68E877A4
void _SET_PLAYER_STATUS_TIMER(int p0, Hash p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045084B0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_STATUS_TIMER",
 "estimate_confidence": "low",
 "estimate_evidence": "player-info +0x10d8 object +0x18 = {mode, game time + ms}; scripts pass (player, 3600000, 0) when a buddy is dismissed and (player, 6000, 2) after a chase; noun is a guess"
}
```
