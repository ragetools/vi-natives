---
ns: AUDIO
confidence: rage.tools estimate low
---
## _PUSH_RADIO_OVERRIDE_FOR_FRONTEND

```c
// 0x9D27516D9F8BE4F7
BOOL _PUSH_RADIO_OVERRIDE_FOR_FRONTEND(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF7570",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_PUSH_RADIO_OVERRIDE_FOR_FRONTEND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (settings struct) -> bool: emitter from 140643db0(DAT_14ab5cdf8, 1) (skips when the player emitter +0x3d7 is set, else 140643e10(+0xf90, kind 1)) -> 1414e4fc0; one call (discoverables); what emitter kind 1 is, is a guess"
}
```
