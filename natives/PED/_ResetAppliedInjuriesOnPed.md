---
ns: PED
aliases: ["RESET_FACIAL_IDLE_ANIM"]
confidence: rage.tools estimate low
---
## _RESET_APPLIED_INJURIES_ON_PED

```c
// 0x45B71D2E50847A12
void _RESET_APPLIED_INJURIES_ON_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4B00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_APPLIED_INJURIES_ON_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped) -> 144be4530: archetype +0x264 health check, looks up a per-ped record (140c65620) of ids in the 0x190-byte bucket table 147bdcfd8 and reapplies them to component 0x15 +0x20; story script calls it on the player after removing pedappearance outfit items"
}
```
