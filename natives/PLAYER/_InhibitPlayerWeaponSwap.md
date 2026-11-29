---
ns: PLAYER
confidence: rage.tools estimate low
---
## _INHIBIT_PLAYER_WEAPON_SWAP

```c
// 0x4541F51EECC19AE1
void _INHIBIT_PLAYER_WEAPON_SWAP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502A20",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_INHIBIT_PLAYER_WEAPON_SWAP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> void: FUN_144515d60 queues command type 6 with the value and a zero vector on DAT_14a9ec928 (FUN_141dc53d0); the weapon-swap reading is the earlier estimate, not shown"
}
```
