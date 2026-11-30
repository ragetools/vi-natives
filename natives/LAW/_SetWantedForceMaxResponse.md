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
 "estimate_evidence": "On a type-1 incident raises the response level to 3 via the escalation helper shared with _ESCALATE_INCIDENT_RESPONSE and sets bit 5 of +0xb245; scripts call it when the player is close to the scene."
}
```
