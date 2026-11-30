---
ns: MISC
aliases: ["_TELEMETRY_SET_HASH"]
confidence: rage.tools exe-ghidra-medium
---
## _TELEMETRY_SET_CHAPTER

```c
// 0xB925DED879B99E58
void _TELEMETRY_SET_CHAPTER(Hash chapter);
```

## Parameters
* **chapter**:

## Research
```json
{
 "rva": "0x044CAED0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Writes the session object DAT_149e24d98 +0x1c8 when it changes (notifying first); scripts pass joaat chapter3/chapter5 behind a tunable bool, next to 0xF307 which sets +0x1c0 of the same object",
 "estimate": "MISC::_TELEMETRY_SET_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> FUN_145a4cfc0: DAT_149e24d98 +0x128 through FUN_141cedaf0 (the object whose +0x1C0 the suspect TIMERA pair reads); scripts pass 0xC1D950A4; guess"
}
```
