---
ns: HUD
aliases: ["STAT_GET_BLOCK"]
confidence: rage.tools exe-ghidra-consensus
---
## _CREATE_LOCALIZED_TEXT_FROM_INT

```c
// 0xD6D72999D007EBF0
Any _CREATE_LOCALIZED_TEXT_FROM_INT(int value);
```

## Parameters
* **value**:

## Return value

## Research
```json
{
 "rva": "0x03758870",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Sorts between _CREATE_EMPTY_LOCALIZED_TEXT and _CREATE_LOCALIZED_TEXT_WITH_ARGS; allocates the same localized-text object (pool 0x148fdc8f8) and constructs it from one int cell. shared.cs converts boxed int arguments with it. | blind second reading: _CREATE_LOCALIZED_TEXT_FROM_HASH"
}
```
