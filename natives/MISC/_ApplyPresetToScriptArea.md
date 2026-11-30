---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _APPLY_PRESET_TO_SCRIPT_AREA

```c
// 0xD83ECC83805F6A82
BOOL _APPLY_PRESET_TO_SCRIPT_AREA(int area, Hash presetHash);
```

## Parameters
* **area**:
* **presetHash**:

## Return value

## Research
```json
{
 "rva": "0x03C18850",
 "calls": 340,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Script area + hash: looks the hash up in a table of item lists, clones each item into the area replacing extensions of the same type; returns found. 340 calls with _TAG_GET_AREA + constant hashes.",
 "estimate": "MISC::_APPLY_PRESET_TO_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: area id + hash -> 142b08de0 walks the item list of the hash in DAT_14ab5d200; none of the preset hashes (0x6D7D2E28, 0xA9D02158, 0x7EAA9949...) resolves"
}
```
