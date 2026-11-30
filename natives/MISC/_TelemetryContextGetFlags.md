---
ns: MISC
aliases: ["TIMERA"]
confidence: rage.tools estimate low
---
## _TELEMETRY_CONTEXT_GET_FLAGS

```c
// 0x2538D1A96F333EA8
int _TELEMETRY_CONTEXT_GET_FLAGS();
```

## Return value

## Research
```json
{
 "rva": "0x044CAAA0",
 "calls": 183,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_TELEMETRY_CONTEXT_GET_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1414eab50 returns the int at DAT_149e24d98+0x1c0 (0 when absent); 0xF307 writes the same field (+0x128+0x98) and every site is F307(this() | 2) after a world event; the object also holds the shop session; noun guessed"
}
```
