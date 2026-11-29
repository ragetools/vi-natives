---
ns: HUD
confidence: rage.tools estimate low
---
## _START_CREDITS_SECTION

```c
// 0xC05AC6E32BFBAC7F
BOOL _START_CREDITS_SECTION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CE350",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_START_CREDITS_SECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: posts the hash to the UI screen joaat \"Credits\" 0xA053BDA2 through FUN_1423098a0 on manager FUN_141883db0; finalecredits calls it with 0x1B7285FE, then sets its started flag, triggers a music event and waits 5000 ms; START sorts before STOP of 0xD37D"
}
```
