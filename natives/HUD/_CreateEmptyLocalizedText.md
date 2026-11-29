---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_EMPTY_LOCALIZED_TEXT

```c
// 0xF6A70862450D627C
Any _CREATE_EMPTY_LOCALIZED_TEXT();
```

## Return value

## Research
```json
{
 "rva": "0x03758810",
 "calls": 108,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "0 args -> new GC object from pool DAT_148fdc8f8 constructed empty (vtable 0x146501820 + empty string handle 0x1467165d0); same class as 2383, which fills it from a label; 57x *p2 = F6A7() as a default value; no bracket (block 0x3758... of text constructors EA1B, F6A7, D6D7, 6A8A, C353, 2383)"
}
```
