---
ns: MISC
aliases: ["_IS_TERRITORY_FEATURE_VISIBLE"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_TASK_OF_COMPOUND_SEEN

```c
// 0xCD5634ADD7BE2625
BOOL _IS_TASK_OF_COMPOUND_SEEN(Hash compound, Hash task);
```

## Parameters
* **compound**:
* **task**:

## Return value

## Research
```json
{
 "rva": "0x03C0F140",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "returns byte +5 of the compound task entry (142afa460); 0xF3DD sets that byte to 1; scripts skip tasks for which it is set when building notifications",
 "estimate": "MISC::_IS_TERRITORY_FEATURE_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, hash) -> 142afa460 record, returns its byte +5; compound* programs; meaning of the byte unknown, kept above 2F2C by address order"
}
```
