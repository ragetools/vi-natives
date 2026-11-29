---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_TRANSITION_PRESET_STAGE

```c
// 0xAD8AF72A3A7F5A90
void _SET_TRANSITION_PRESET_STAGE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91770",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_TRANSITION_PRESET_STAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> void: 143348400 on singleton 0x14856e340 looks the hash up in the current script's active entry (sub-map +0x38) and passes it to 1416511d0; the noun cannot match the REQUEST_ / IS_ / SET_S members of the singleton because it sorts after SET_TIME_SCALE"
}
```
