---
ns: DATABINDING
aliases: ["_SET_THREAD_CALLBACK_PRIMARY"]
confidence: rage.tools estimate low
---
## _DATABINDING_SET_SCRIPT_PRE_CALLBACK

```c
// 0xFC60D4FAC8B8742B
void _DATABINDING_SET_SCRIPT_PRE_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD030",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "DATABINDING::_DATABINDING_SET_SCRIPT_PRE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(delegate) -> 141867cc0 -> same per-thread table DAT_1474f92b0/b8 as 0x81C0, slot 0; native.cs calls it just before 0x81C0 at script start. Slot meaning guessed."
}
```
