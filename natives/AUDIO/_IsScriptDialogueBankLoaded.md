---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_SCRIPT_DIALOGUE_BANK_LOADED

```c
// 0x49243ABE3D72C715
BOOL _IS_SCRIPT_DIALOGUE_BANK_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF6750",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_SCRIPT_DIALOGUE_BANK_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: thunk_FUN_142f71d10 finds the hash at +0x18 in table DAT_147efe948 (0x28-byte entries, count DAT_147efe944) and returns byte +0x21; scripts call 0x214EBCB2 (x28: _REGISTER_SCRIPTED_DIALOGUE_BANK, low) on the same hash first; SCRIPT_ sorts below SCRIPTED_"
}
```
