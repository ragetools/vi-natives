---
ns: NETWORK
confidence: rage.tools estimate low
---
## _REFRESH_COMMERCE_SETTINGS

```c
// 0x9C14A58ACAFF1F22
void _REFRESH_COMMERCE_SETTINGS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C16160",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_REFRESH_COMMERCE_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "On manager DAT_14aad5e08: true rebuilds a string into its object (+0x288) when online; false re-requests after a time difference. Called with a tunable bool after the inbox refresh 0x2C0B for feed 0xF10E895C. Subsystem unclear."
}
```
