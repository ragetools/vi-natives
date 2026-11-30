---
ns: DATABINDING
aliases: ["_SET_THREAD_CALLBACK_SECONDARY"]
confidence: rage.tools estimate low
---
## _DATABINDING_SET_SCRIPT_POST_CALLBACK

```c
// 0x81C0D8996594720F
void _DATABINDING_SET_SCRIPT_POST_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CCFE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "DATABINDING::_DATABINDING_SET_SCRIPT_POST_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(delegate) -> 141501670 -> per-thread table DAT_1474f92b0/b8 keyed by thread id (TLS +0x348), slot 1; native.cs registers it right after 0xFC60 (slot 0) at script start. Slot meaning guessed."
}
```
