---
ns: AUDIO
aliases: ["_0xBF3948AADF480964"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_AUDIO_MIX_SCENE_ACTIVE

```c
// 0xBF3948AADF480964
BOOL _IS_AUDIO_MIX_SCENE_ACTIVE(Hash scene);
```

## Parameters
* **scene**:

## Return value

## Research
```json
{
 "rva": "0x04BF5600",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Compares a hash with the id (+0x18) of the current entry and the active list in an audio global; no script call sites. | third blind reading agrees: _IS_AUDIO_MIX_ACTIVE"
}
```
