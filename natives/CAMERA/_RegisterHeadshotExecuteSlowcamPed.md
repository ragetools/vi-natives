---
ns: CAMERA
aliases: ["_REACTIVATE_PED_HEADSHOT_EXECUTE_SLOWCAM"]
confidence: rage.tools estimate low
---
## _REGISTER_HEADSHOT_EXECUTE_SLOWCAM_PED

```c
// 0x11C1E06D679085AE
void _REGISTER_HEADSHOT_EXECUTE_SLOWCAM_PED(Ped p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD58A0",
 "calls": 105,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "CAMERA::_REGISTER_HEADSHOT_EXECUTE_SLOWCAM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves ped, gets local player info (+0x10c8) and inserts/updates ped id in a hash map at +0x1790 with two bool bytes. Third-party dump calls it REACTIVATE_PED_HEADSHOT_EXECUTE_SLOWCAM (out of order); scripts call (ped,1,1) on combat peds."
}
```
