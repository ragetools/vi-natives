---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_BLEEDING

```c
// 0x17E214FB5D7EA2AD
void _RESET_PED_BLEEDING(Ped p0);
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
 "estimate_evidence": "(ped) -> 144be44f0: injury component 0x15 (145049640) clears bit 1 of +0x17, recomputes the +0x89 state from 140b44ea0 and refreshes the per-part entries; noun guessed"
}
```
