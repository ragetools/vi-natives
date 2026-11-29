---
ns: PED
confidence: rage.tools estimate low
---
## _SET_AI_DECISION_FLAGS

```c
// 0x0CFD5B7FA2B4C3AC
void _SET_AI_DECISION_FLAGS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C121F0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_AI_DECISION_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, flags 1/2) -> 143c289b0: decision maker component 144fdf400 -> 1439c06c0: bit 0 to 1413ce0e0, bit 1 sets/clears bit 2 of +0xe4b of ped component 144fa1860; scripts pass 1 or 2; meaning guessed"
}
```
