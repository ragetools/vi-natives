---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_NAME_OF_ENTITY

```c
// 0xF6C8012824E056C7
int _TAG_GET_NAME_OF_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04466BD0",
 "calls": 732,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "145bad560: entity handle (2 cells, resolved as CDynamicEntity by 1407ba630) -> 141db6730 finds the registry entry and returns its tag hash, 0 if none; scripts switch on the result against tag literals and pass it to 0xC181F49F6446A4A6"
}
```
