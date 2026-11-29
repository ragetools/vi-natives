---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_UPDATE_PENDING_JOBS

```c
// 0xEC0416C84F509BFF
void _TAG_UPDATE_PENDING_JOBS();
```

## Research
```json
{
 "rva": "0x044688B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_UPDATE_PENDING_JOBS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk 14223c950: registers callbacks 14223c9a0/14223c9b0 on global object 0x147453b90+0x28 (142213a50/142213b10) and on failure calls 14223cac0(1); called once after _0x8EC3 (bank sound play) in an async method; word is a guess sorted after _TAG_UNREGISTER_*"
}
```
