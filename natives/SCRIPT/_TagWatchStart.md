---
ns: SCRIPT
aliases: ["_TAG_UPDATE_PENDING_JOBS"]
confidence: rage.tools estimate low
---
## _TAG_WATCH_START

```c
// 0xEC0416C84F509BFF
void _TAG_WATCH_START();
```

## Research
```json
{
 "rva": "0x044688B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_WATCH_START",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> 14223c950 on global object 0x147453b90: registers callbacks on +0x28 and starts a platform async op (E_FAIL path calls 14223cb30); the delegate slot is filled by 0x37CE04C68AA1A8A0; one call in gamemodes after a soundbank sound play"
}
```
