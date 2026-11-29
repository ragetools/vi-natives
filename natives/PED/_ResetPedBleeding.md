---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_BLEEDING

```c
// 0x17E214FB5D7EA2AD
void _RESET_PED_BLEEDING(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4C70",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_BLEEDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144be44f0 -> 140b44e50: injury component 0x15 (145049640) clears bit 1 of +0x17 and reapplies a computed value to +0x20 (140b44ea0 -> 14151a710); billionairehouseattack calls it on the player after stopping an anim postfx; between 0x6A46 and RESET_PED_BRAWLING_STYLE; noun shares the wound vocabulary of 0x18E4, guessed"
}
```
