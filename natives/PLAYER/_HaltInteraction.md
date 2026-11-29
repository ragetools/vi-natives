---
ns: PLAYER
confidence: rage.tools estimate low
---
## _HALT_INTERACTION

```c
// 0xE269CCAD7058F5EE
void _HALT_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045025D0",
 "calls": 1799,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_HALT_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle): sets bit 1 of +0x8C (FUN_1420f4ae0); counterpart of 0x1E21; verb invented"
}
```
