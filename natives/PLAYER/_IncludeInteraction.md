---
ns: PLAYER
confidence: rage.tools estimate low
---
## _INCLUDE_INTERACTION

```c
// 0x9D6986B2C94D16FD
void _INCLUDE_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502930",
 "calls": 205,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_INCLUDE_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle): clears bit 5 of +0x8C (FUN_145e53df0); 0xD3A9 clear-group < this < 0xE8BB set-group < 0x5960 set-child; verb invented"
}
```
