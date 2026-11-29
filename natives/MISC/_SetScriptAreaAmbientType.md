---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPT_AREA_AMBIENT_TYPE

```c
// 0xF2B48E17ABB06A33
void _SET_SCRIPT_AREA_AMBIENT_TYPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A760",
 "calls": 21,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_AREA_AMBIENT_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1cb70: area 1413975d0 -> extension 0x78 +8 = hash and extension 0x2d +0x18 = hash, refresh (140f139d0) if either changed; hashes 0xBBD57BED (\"empty\"), 0xF090CDE8 right after _APPLY_PRESET_TO_SCRIPT_AREA; what the two extensions are is unknown"
}
```
