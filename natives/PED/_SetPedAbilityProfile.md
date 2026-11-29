---
ns: PED
aliases: ["_SET_PED_ACTIVE_PLAYER_TYPE"]
confidence: rage.tools estimate low
---
## _SET_PED_ABILITY_PROFILE

```c
// 0x378F4D204D7A52F1
void _SET_PED_ABILITY_PROFILE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7860",
 "calls": 78,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_ABILITY_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): FUN_1435fd6d0 looks the hash up in registry DAT_14a9e8908 (lock DAT_149e40620) and stores the record in component FUN_144f3aef0 +0xa50; literal hashes 0x26AE5C1C, 0xA03A4F63 unresolved; must sort just below SET_PED_ACCURACY; the profile kind is unknown"
}
```
