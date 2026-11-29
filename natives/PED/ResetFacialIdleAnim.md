---
ns: PED
confidence: rage.tools estimate low
---
## RESET_FACIAL_IDLE_ANIM

```c
// 0x45B71D2E50847A12
void RESET_FACIAL_IDLE_ANIM(Entity p0);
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
 "estimate": "PED::RESET_FACIAL_IDLE_ANIM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144be4530 -> 140c65570: archetype +0x264 check (144ead9e0), looks up a per-ped record in the 0x190-bucket table 147bdcfd8 (140c65620) and reapplies it to component 0x15 +0x20 (+0x188/+0x1b0, 140c65750); story000 calls it on the player after an appearance change; GTA V RESET_FACIAL_IDLE_ANIM(Ped) is the only untaken list name in RESERVE_AMBIENT_PEDS..RESET_PED_BRAWLING_STYL"
}
```
