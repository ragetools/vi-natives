---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_TEXT_MESSAGE_DATA_VERSION

```c
// 0x6E4F3215992D8BC6
int _GET_TEXT_MESSAGE_DATA_VERSION();
```

## Return value

## Research
```json
{
 "rva": "0x03CD34A0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> int: DAT_1492dfb80 [0]; shared.cs stores it beside an array of TextMessageSaveData sized by 0x1E39 and reloads when the value changes (func_5FA883); TEXT sorts between _GET_SECONDS_SINCE_BASE_YEAR and _GET_YEAR_FROM_SECONDS"
}
```
