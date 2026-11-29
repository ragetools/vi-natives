---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_TAG_HASHES_OF_ENTITY

```c
// 0x02ABA24F57D5672D
Entity _TAG_GET_TAG_HASHES_OF_ENTITY(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04467980",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "(entity, scope) -> span: 144472470: CDynamicEntity (1407ba630) -> its tag (141db6730, core of _TAG_GET_NAME_OF_ENTITY) -> 144472290 -> 141817e90(tag, scope), the label-hash array 0x30C7 (_TAG_GET_TAG_HASHES, next handler) returns; X_OF_ENTITY before X"
}
```
