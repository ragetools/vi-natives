---
ns: MISC
aliases: ["_GET_DIRT_LEVEL_DATA"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_DEFAULT_OUTFIT_COLLECTION_FOR_PERSCHAR

```c
// 0x9FB536C1F4096ED3
int _GET_DEFAULT_OUTFIT_COLLECTION_FOR_PERSCHAR(Hash perschar, Hash category, Any* outCount);
```

## Parameters
* **perschar**:
* **category**:
* **outCount**:

## Return value

## Research
```json
{
 "rva": "0x03E85170",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Searches the player-character table 14ab569c8 (as 2A61) by character, category 0x3DB5F65A and entry, builds an outfit collection (default handle 1498f7828); script passes the result to _GET_ELEMENTS_OF_OUTFIT and _RELEASE_OUTFIT_COLLECTION. | third blind reading agrees: _GET_DEFAULT_OUTFIT_COLLECTION"
}
```
