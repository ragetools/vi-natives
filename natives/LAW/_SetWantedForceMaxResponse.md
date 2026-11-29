---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_FORCE_MAX_RESPONSE

```c
// 0xD83248EA117A958C
void _SET_WANTED_FORCE_MAX_RESPONSE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91CD0",
 "calls": 30,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_FORCE_MAX_RESPONSE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id): FUN_143e95330 raises the incident response level +0xb268 to 3 via FUN_140e4f3f0 (also the suspect ped +0x5f84; FUN_14595d420(inc, 1) at level 3) and sets bit 5 of +0xb245; what level 3 means is unread; after 0xF1DA"
}
```
