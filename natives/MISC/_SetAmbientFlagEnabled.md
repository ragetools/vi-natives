---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_AMBIENT_FLAG_ENABLED

```c
// 0xAFC818779E5946F7
void _SET_AMBIENT_FLAG_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A4A0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_AMBIENT_FLAG_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index 0..6, bool): 145a2e890 gets system 1452005b0(0x37), class check 0xA6D9BAFA, clears bit index of the bitset at +0x98 when true and sets it when false; scripts call (5, 0) on entry and (5, 1) on exit; system unidentified; must sort between 0x0888 and _SET_AREA_DATA_BOOL"
}
```
