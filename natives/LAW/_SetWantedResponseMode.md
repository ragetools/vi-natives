---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_RESPONSE_MODE

```c
// 0x701688175A848643
void _SET_WANTED_RESPONSE_MODE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD8C60",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_RESPONSE_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "(int 0..6): 0x143cdc730 stores it in global 0x148efe7d8, read only by a law entity test using the ped law component; shared.cs sets 3/4 per state and caches the last value."
}
```
