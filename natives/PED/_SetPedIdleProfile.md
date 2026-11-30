---
ns: PED
aliases: ["_SET_PED_INVESTIGATION_PROFILE"]
confidence: rage.tools estimate low
---
## _SET_PED_IDLE_PROFILE

```c
// 0xA2EC0942BAD52D3C
void _SET_PED_IDLE_PROFILE(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD92E0",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_IDLE_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,hash): FUN_144be0e90 stores the hash at +0x160 of the targeting component FUN_144ef6280 (one of five profile slots +0x158..+0x168) and rebuilds component slot 0xb via a sorted profile table (shared with _SET_PED_DRUNKNESS); scripts pair it with 0x6B61 on guards. Noun guessed."
}
```
