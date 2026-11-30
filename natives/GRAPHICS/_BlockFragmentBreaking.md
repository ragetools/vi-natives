---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _BLOCK_FRAGMENT_BREAKING

```c
// 0x0BB4E5BDAF5B995F
void _BLOCK_FRAGMENT_BREAKING(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C05DD0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_BLOCK_FRAGMENT_BREAKING",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): writes global byte 0x148d3be60, which gates a per-frame engine pass. Called 1/0 in a task enter/exit pair; the noun is a guess."
}
```
