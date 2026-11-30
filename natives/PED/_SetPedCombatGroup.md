---
ns: PED
aliases: ["_SET_PED_COMBAT_ATTRIBUTE_HASH"]
confidence: rage.tools estimate low
---
## _SET_PED_COMBAT_GROUP

```c
// 0xBE1B8DA3428AAFFE
void _SET_PED_COMBAT_GROUP(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7BC0",
 "calls": 110,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_COMBAT_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "looks up a combat preset by hash and copies it onto the ped: reload, ammo in clip, firing pattern (+0x17f0), +0x1804..+0x1810, ranges +0x15b0..; scripts pass Hash(\"law\") next to _SET_PED_COMBAT_INFO. modpapi's ATTRIBUTE_HASH would sort before SET_PED_COMBAT_ATTRIBUTES."
}
```
