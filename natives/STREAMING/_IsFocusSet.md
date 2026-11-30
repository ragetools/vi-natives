---
ns: STREAMING
aliases: ["_IS_GLOBAL_OVERRIDE_ACTIVE"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_FOCUS_SET

```c
// 0x81BF65AC657CD72E
BOOL _IS_FOCUS_SET();
```

## Return value

## Research
```json
{
 "rva": "0x044698A0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "0/1; returns DAT_14ab56f20 != 0 (written by 145885500, 14275ff10/ff60, 145ebac70); gamemodes calls STREAMING.CLEAR_FOCUS() only when it returns true; that the flag is the focus override is inferred from that use | blind second reading: _IS_FOCUS_SET"
}
```
