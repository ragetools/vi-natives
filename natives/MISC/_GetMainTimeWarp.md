---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_MAIN_TIME_WARP

```c
// 0xA2BA141A894AAF2E
float _GET_MAIN_TIME_WARP();
```

## Return value

## Research
```json
{
 "rva": "0x0445E350",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_MAIN_TIME_WARP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> float from timer block 0x14a15e080 at +0x80 or +0x100, picked by thread frame flags +0x12d8 (bit 5, bits 1-2); scripts call 0x903D65451CCA559A(1.0) when it is >= 1.0; looks like a time scale, word guessed"
}
```
