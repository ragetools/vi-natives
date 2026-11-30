---
ns: PED
aliases: ["_SET_EVENT_GROUP_FLAG"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_FACTION_ENABLED

```c
// 0xB9779FC2E144E599
void _SET_FACTION_ENABLED(int id, BOOL toggle);
```

## Parameters
* **id**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BD6D70",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Looks an int id up in a hash table and sets/clears bit1 of a flag byte in the matched large struct; scripts call it with 1 at activity start and 0 at teardown next to REMOVE_RELATIONSHIP_GROUP. | third blind reading agrees: _SET_FACTION_ENABLED"
}
```
