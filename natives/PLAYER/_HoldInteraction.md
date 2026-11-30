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
 "estimate_evidence": "(interaction) -> sets bit 2 of +0x8C; 0xD54B (just before) clears it; same call pattern as 0xD54B with func_030EF8. Verb invented."
}
```
