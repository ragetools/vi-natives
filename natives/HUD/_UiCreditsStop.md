---
ns: HUD
aliases: ["_STOP_CREDITS_SECTION"]
confidence: rage.tools exe-ghidra-medium
---
## _UI_CREDITS_STOP

```c
// 0xD37D3779046E96A2
BOOL _UI_CREDITS_STOP(int creditsHash);
```

## Parameters
* **creditsHash**:

## Return value

## Research
```json
{
 "rva": "0x044CE3B0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Reads the current item of the Credits screen (0xA053BDA2); if it equals the argument closes the screen (FUN_1423555d0) and returns true; scripts call it on teardown right before _UI_CREDITS_RELEASE with the same hash.",
 "estimate": "HUD::_STOP_CREDITS_SECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: reads the current item of the \"Credits\" (0xA053BDA2) screen (FUN_14583f040); when it equals the argument, closes it (FUN_1423555d0(0xA053BDA2)) and returns true; scripts call it on cleanup only when the started flag is set and the finished flag is not, before 0x65093F2D88251388(same hash)"
}
```
