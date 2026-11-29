---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_FORCE_SUPPRESS_CRIMES

```c
// 0xD41C3E867A5D4652
void _SET_FORCE_SUPPRESS_CRIMES(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E90630",
 "calls": 115,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_FORCE_SUPPRESS_CRIMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): sets bit 5 of DAT_14a1e8940; crime processing FUN_140f4a1b0 / FUN_141c39210 return early on (byte & 0x2a), i.e. bits 1, 3 and 5; siblings bit 6 0x17F3890A33BB0E1C, bit 7 0xBD98CF676638B3A1, bit 3 0x6BB683296837DCDB are all unnamed, so no family word is fixed; unchanged"
}
```
