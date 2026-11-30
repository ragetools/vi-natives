---
ns: ENTITY
aliases: ["_GET_ENTITY_ITEM_LABEL"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_ENTITY_LABEL_HASH

```c
// 0x2DAD857725B788D7
Hash _GET_ENTITY_LABEL_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0A250",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142ff4f50(&out, entity, 0, 4) resolves a text-label hash from item components and several fallbacks, checked by 141cd5270 (shared with DOES_TEXT_LABEL_EXIST); not item-only. Scripts box it as a HashString into formatted UI text. | adjudicated (B)"
}
```
