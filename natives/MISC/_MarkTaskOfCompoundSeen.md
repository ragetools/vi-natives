---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _MARK_TASK_OF_COMPOUND_SEEN

```c
// 0xF3DDB629AF1F6698
void _MARK_TASK_OF_COMPOUND_SEEN(Hash compound, Hash task);
```

## Parameters
* **compound**:
* **task**:

## Research
```json
{
 "rva": "0x03C0F660",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "sets byte +5 of the compound task entry (142afa460) to 1 when 0; 0xCD56 reads it; scripts call it after 0x5817/0x1D7F/0x468C on the same (compound, task)",
 "estimate": "MISC::_MARK_TASK_OF_COMPOUND_SEEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, item hash): thunk 142afbe80 sets byte +5 of the compound item entry (142afa460) to 1 if 0, no event; 0xCD56 reads that byte; scripts call it right after 0x5817/0x1D7F/0x468C and when the item flag 2 is set; meaning of the byte unknown"
}
```
