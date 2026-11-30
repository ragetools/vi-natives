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
 "estimate_evidence": "143e96410 sets bit 5 of global byte 0x14a1e8940; crime processing returns early on bits 1/3/5; 112 calls, always paired with 0x17F3 (bit 6), set during cutscenes such as outrocs/tensestandoff"
}
```
