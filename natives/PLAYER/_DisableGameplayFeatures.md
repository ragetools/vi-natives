---
ns: PLAYER
confidence: rage.tools estimate low
---
## _DISABLE_GAMEPLAY_FEATURES

```c
// 0xEF835089D65467A5
void _DISABLE_GAMEPLAY_FEATURES(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC9550",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_DISABLE_GAMEPLAY_FEATURES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (byte mask 4/8/182/190): on the local player (DAT_14ab56e38) component 0x2002a, object +0x10868: FUN_1437cf030 clears the mask bits at +0xc, dirty flags 9/10; ENABLE twin 0x20C9AE54C0C7B553 (FUN_144becbb0); what the bits gate is unknown"
}
```
