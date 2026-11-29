---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_EXPLOSIVE_WEAPON_CHEAT_FLAG

```c
// 0xFC2FB742A0E6A6F3
void _SET_EXPLOSIVE_WEAPON_CHEAT_FLAG(int p0, BOOL p1);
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
 "estimate": "PLAYER::_SET_EXPLOSIVE_WEAPON_CHEAT_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, bool) -> void: 143e96530 resolves the player ped (1404b0330) and toggles bit 4 of the obfuscated flag byte +0x10a (key +0x10b) of component 144da6540 +0x1080 (player info); story000's cheat dispatcher (cheat 0x9EC773AE) keeps it on only while the current weapon is 0xDD26FA33; the effect is a guess"
}
```
