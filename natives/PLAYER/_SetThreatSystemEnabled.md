---
ns: PLAYER
aliases: ["_SET_TRANSIENT_GLOBAL_FLAG"]
confidence: rage.tools estimate low
---
## _SET_THREAT_SYSTEM_ENABLED

```c
// 0xB99A6A1A02BBBC84
void _SET_THREAT_SYSTEM_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508E60",
 "calls": 64,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_THREAT_SYSTEM_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "writes only the global byte DAT_146d318b0, read by one engine function (bit 0), consumer unidentified; scripts set 0 at club/party/heist scene start (with sirens, audio flags) and 1 at cleanup; noun is a guess"
}
```
