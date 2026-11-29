---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_STORED_CHARACTER_ITEM_IN_SLOT

```c
// 0xABA6395F01117A29
int _GET_STORED_CHARACTER_ITEM_IN_SLOT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E87D60",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(characterHash player_jason/lucia, slot 0..22) -> hash: 1427cb890 persistent-character record DAT_1478aba10 (0x948), slot struct at +0x68+slot*0x58 copied out, first dword returned; shared.cs compares it with an item and calls clear 0x43B461B03BE025BF(char, slot) / set 0x0FE70805F79483CA(char, item, slot); slots 12 and 2 used for hats 0x9925C067 / glasses 0x05CB9F45"
}
```
