---
ns: SCRIPT
aliases: ["_SCRIPT_STOP_INTERRUPTING_SYSTEM"]
confidence: rage.tools estimate low
---
## _REVOKE_SCRIPT_INTERRUPT_REQUEST

```c
// 0x0A7E1E76CA3769B7
void _REVOKE_SCRIPT_INTERRUPT_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5750",
 "calls": 54,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_REVOKE_SCRIPT_INTERRUPT_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(key hash) -> 144be3e30 -> 141dc5300(DAT_14a9ec928, category 1, key): removes the (thread, key) hold that 0x0B8F0D65765931F0 adds; keys are script hashes or css_ufoaes; what category 1 inhibits is not identified"
}
```
