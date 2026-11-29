---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_THIS_GAME_MODE_AVAILABLE

```c
// 0xDF219CE5868C4DD8
BOOL _IS_THIS_GAME_MODE_AVAILABLE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0F200",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_THIS_GAME_MODE_AVAILABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, BOOL) -> status byte: 142afe9e0 scans the 0x90-byte records at DAT_14aae3b70 +0x24/+0x28 for the hash (returns 8 when absent) and asks the sub-object +0x60 (1429317f0); gamemodes program only, result compared != 0 && != 8, GUID twin 0x30B517F0D9A361B2; DAT_14aae3b70 is a mode manager (story000 special case in 0xEC53); noun a guess, sorts after _IS_TEXTURE_IN_DICT"
}
```
