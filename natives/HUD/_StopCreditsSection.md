---
ns: HUD
confidence: rage.tools estimate low
---
## _STOP_CREDITS_SECTION

```c
// 0xD37D3779046E96A2
BOOL _STOP_CREDITS_SECTION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CE3B0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_STOP_CREDITS_SECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: reads the current item of the \"Credits\" (0xA053BDA2) screen (FUN_14583f040); when it equals the argument, closes it (FUN_1423555d0(0xA053BDA2)) and returns true; scripts call it on cleanup only when the started flag is set and the finished flag is not, before 0x65093F2D88251388(same hash)"
}
```
