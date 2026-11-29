---
ns: PLAYER
confidence: rage.tools estimate low
---
## _HOLD_INTERACTION

```c
// 0x5CFF2D77BF7C43F5
void _HOLD_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502840",
 "calls": 162,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_HOLD_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle): sets bit 2 of +0x8C (FUN_145e53e10); 0xD54B3659 (just before) clears it; meaning of bit 2 unknown, verb invented"
}
```
