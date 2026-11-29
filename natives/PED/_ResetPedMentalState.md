---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_MENTAL_STATE

```c
// 0x54D7E080B8E64ED9
void _RESET_PED_MENTAL_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5060",
 "calls": 113,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_MENTAL_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): FUN_142b840f0(ped, 6) writes the default 6 to the component-0x15 state that D428 sets 0..6; one of twelve unnamed 2-cell handlers in RESERVE_AMBIENT_PEDS_TOTAL..RESET_PED_STAMINA; noun still guessed, nothing new settles it"
}
```
