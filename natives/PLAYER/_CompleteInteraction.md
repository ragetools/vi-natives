---
ns: PLAYER
aliases: ["_0xE395CAB147DE2867"]
confidence: rage.tools estimate low
---
## _COMPLETE_INTERACTION

```c
// 0xE395CAB147DE2867
void _COMPLETE_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD3B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_COMPLETE_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction): queues option 0xFECD3795 on the list _REQUEST_INTERACTION_PRIORITY uses, then command 0x8A06BD20 on library +0x6F90; the one call follows _REQUEST_INTERACTION_PRIORITY(i, 0x1125913D); verb guessed"
}
```
