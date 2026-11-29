---
ns: LAW
aliases: ["SET_DISABLE_AMBIENT_MELEE_MOVE"]
confidence: rage.tools estimate low
---
## _SET_AMBIENT_LAW_IGNORE_PED

```c
// 0xE34DDDDEB5DCE9F9
void _SET_AMBIENT_LAW_IGNORE_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90100",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_AMBIENT_LAW_IGNORE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> void: 143e96dd0 sets bit 4 of the ped law component flags (1420a0320 +0x10) and, when setting, 140d01d50 rebuilds the default-jurisdiction record (+0xcc00) of that component; scripts set it on the player beside _SET_CUSTOM_LAW_DISPATCH_RESPONSE; between SET_ALL_RANDOM_PEDS_FLEE_THIS_FRAME and SET_ANIM_FILTER (the model's word kept)",
 "scripthook_vi_guess": "SET_DISABLE_AMBIENT_MELEE_MOVE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
