---
ns: NETWORK
confidence: rage.tools estimate low
---
## NETWORK_ACTIVITY_SET_CURRENT

```c
// 0x7C2BA845220BDA2D
void NETWORK_ACTIVITY_SET_CURRENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C14750",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::NETWORK_ACTIVITY_SET_CURRENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> 14220f590: the registry DAT_14aae3810 lookup of 0x58BE, logs when missing (0xd4), otherwise nothing (stripped); story000 passes the same hash 0x4EF9B888; RDR NETWORK_ACTIVITY_SET_CURRENT(int) is untaken, has one argument and sorts between the metrics and NETWORK_ARE_HANDLES_THE_SAME; the stripped body cannot confirm it"
}
```
