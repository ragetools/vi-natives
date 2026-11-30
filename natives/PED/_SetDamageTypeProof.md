---
ns: PED
aliases: ["_SET_DAMAGE_TYPE_IMMUNITY_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_DAMAGE_TYPE_PROOF

```c
// 0xBB571B3FB0D89FC1
void _SET_DAMAGE_TYPE_PROOF(Ped p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD6260",
 "calls": 228,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DAMAGE_TYPE_PROOF",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets bit2 of the per-damage-type byte +0xE8+type*0xC of the ped's damage-modifier record; 228 calls, often beside huge max health and invincibility-style config flags (type 4, 8), so likely a per-type proof flag."
}
```
