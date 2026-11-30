---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _IS_TOP_STATE_OF_COMPOUND

```c
// 0x8BAF5C1B28EA8D8D
BOOL _IS_TOP_STATE_OF_COMPOUND(Hash compound, Hash state);
```

## Parameters
* **compound**:
* **state**:

## Return value

## Research
```json
{
 "rva": "0x03C0F260",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "compound record (142ace480) int +0x58 == state hash; +0x58 is the prioritised current state another native sets; scripts test it with state hashes (0xB061F464) and loop over a state list",
 "estimate": "MISC::_IS_TOP_STATE_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, hash) -> compound record (thunk 142ace490) int +0x58 == hash; +0x58 is set by 0x7794 (142afb000, refused when the current one has a higher priority byte +0xc in the compound definitions) and cleared by 0xBAE6 (142afb110), both posting a compound event; scripts: if flag then 0x7794 else if this then 0xBAE6; noun guessed, bracket IS_TEXTURE_IN_DICT..IS_TRACKED_PED_VIS"
}
```
