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
 "estimate_evidence": "On the SET_SNOW environment singleton, looks the hash up in the current script's active entry sub-map (+0x38) and passes it on; scripts use it as the else-branch of storing 0x7F5ACEFF's result. Noun is a guess."
}
```
