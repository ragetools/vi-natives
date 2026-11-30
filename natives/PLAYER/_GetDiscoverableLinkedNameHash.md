---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _GET_DISCOVERABLE_LINKED_NAME_HASH

```c
// 0xB649EB465F68C63D
Hash _GET_DISCOVERABLE_LINKED_NAME_HASH(Hash nameHash);
```

## Parameters
* **nameHash**:

## Return value

## Research
```json
{
 "rva": "0x03C1AD50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "143c1bfc0 binary-searches the discoverable manager 14161fd90 table +0xe8 (count +0xf0) for the hash and returns the entry's first dword; result goes to _CREATE_LOCALIZED_TEXT and is compared with GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY. | blind second reading: _GET_DISCOVERABLE_NAME_TEXT_HASH"
}
```
