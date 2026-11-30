---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _FIND_SCRIPT_HANDLER_THREAD

```c
// 0x8EF2A9CC2B86553B
int _FIND_SCRIPT_HANDLER_THREAD(int handlerId);
```

## Parameters
* **handlerId**:

## Return value

## Research
```json
{
 "rva": "0x044FEA80",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_145505ae0 scans table DAT_147bc4e38 (count DAT_147bc4e34, stride 0x18) for key == id and returns its thread id (+0xC), pruning dead entries; shared.cs feeds result to IS_THREAD_ACTIVE; shares helper with _FIND_SCRIPT_HANDLER",
 "estimate": "SCRIPT::_FIND_SCRIPT_HANDLER_THREAD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> int: FUN_141232b50 -> FUN_145505ae0 scans table DAT_147bc4e38 (count DAT_147bc4e34) for key +4 == id; shared passes the result as the thread argument of its _CALL_SCRIPT_THREAD_METHOD wrapper (func_1447D0) and treats > 0 as present; X_THREAD sorts before X_WITH_CALLBACK and X"
}
```
