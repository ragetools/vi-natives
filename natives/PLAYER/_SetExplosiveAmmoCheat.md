---
ns: PLAYER
aliases: ["_SET_EXPLOSIVE_WEAPON_CHEAT_FLAG"]
confidence: rage.tools estimate low
---
## _SET_EXPLOSIVE_AMMO_CHEAT

```c
// 0xFC2FB742A0E6A6F3
void _SET_EXPLOSIVE_AMMO_CHEAT(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90510",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_EXPLOSIVE_AMMO_CHEAT",
 "estimate_confidence": "low",
 "estimate_evidence": "143e96530 resolves the player ped and toggles bit 4 of the obfuscated flag byte +0x10a of player info (+0x1080); story000 cheat code clears it unless the current weapon is 0xDD26FA33; which cheat is a guess"
}
```
