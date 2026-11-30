---
ns: MISC
aliases: ["_GET_IDENTIFIER_OF_KIT_ATTRIBUTE"]
confidence: rage.tools estimate low
---
## _GET_IDENTIFIERS_OF_KIT_ATTRIBUTE

```c
// 0xEE7226110FF2DCC4
BOOL _GET_IDENTIFIERS_OF_KIT_ATTRIBUTE(Any p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E85B00",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_IDENTIFIERS_OF_KIT_ATTRIBUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "(kit, attribute hash, &HashString[]) -> bool: kit attribute lookup 143e46150 plus 143e48f50 expansion fill the array. Scripts pass Hash(\"pedappearance\") and test items for swimwear/sunglasses."
}
```
