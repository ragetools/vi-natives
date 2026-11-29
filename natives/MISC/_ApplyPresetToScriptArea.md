---
ns: MISC
confidence: rage.tools estimate low
---
## _APPLY_PRESET_TO_SCRIPT_AREA

```c
// 0xD83ECC83805F6A82
BOOL _APPLY_PRESET_TO_SCRIPT_AREA(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C18850",
 "calls": 340,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_APPLY_PRESET_TO_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: area id + hash -> 142b08de0 walks the item list of the hash in DAT_14ab5d200; none of the preset hashes (0x6D7D2E28, 0xA9D02158, 0x7EAA9949...) resolves"
}
```
