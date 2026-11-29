---
ns: PED
confidence: rage.tools estimate low
---
## _SET_BLOCK_PED_REACTIONS

```c
// 0xB60F8316E79B116D
void _SET_BLOCK_PED_REACTIONS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD5BE0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_BLOCK_PED_REACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> 144be39c0: mood/personality component 144fa1860 +0xE68 bit 54 = bool; clubvideo sets it with _SET_PED_PERSONALITY, billionairepickup clears it with combat attributes; SET_BLOCK_ < SET_BLOCKING; reaction noun is the estimate's"
}
```
